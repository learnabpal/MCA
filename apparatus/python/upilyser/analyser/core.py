import csv
import math
import random
from collections import deque
from datetime import date, datetime, timedelta
from io import StringIO
from pathlib import Path
from typing import TextIO, cast, get_args, Literal, TypedDict




Status = Literal[ "SUCCESS", "FAILURE" ]


class Txn(TypedDict) :
	txn_id: str
	timestamp: datetime
	sender: str
	receiver: str
	amount: float
	status: Status


# create the list of fields/keys of the Txn.
FIELDS = list(Txn.__annotations__.keys())
FLAGGED_TXN_FIELDS = [ *FIELDS, "risk_score", "risk_level", "reasons" ]

randomiser = random.Random(42)
DATE_FORMAT = "%Y-%m-%d %H:%M:%S"


def insertion_sort( items, key_fn, descending = False ) :
	"""Sort a list manually using insertion sort."""
	result = items[ : ]
	for index in range(1, len(result)) :
		current = result[ index ]
		position = index - 1
		while position >= 0 :
			previous_key = key_fn(result[ position ])
			current_key = key_fn(current)
			move_item = previous_key < current_key if descending else previous_key > current_key
			if not move_item : break
			result[ position + 1 ] = result[ position ]
			position -= 1
		result[ position + 1 ] = current
	return result


def generate_txns( file_path, count = randomiser.randint(450, 550) ) :
	"""Create a CSV containing normal transactions and a few demonstration anomalies."""
	dx = 14  # days
	# start time is dx days before today.
	start_time = datetime.now().replace(microsecond = 0) - timedelta(days = dx)
	# 10 sender ids.
	senders = [ f"UPI{number:04d}" for number in range(1, 11) ]
	# 25 merchant ids.
	receivers = [ f"MERCHANT{number:04d}" for number in range(1, 26) ]
	
	txns: list[ Txn ] = [ ]
	tid = 0
	# random txns with random time as start time + a random second value between 0 and dx days.
	for number in range(count) :
		txns.append(
			Txn(
				txn_id = f"TXN{tid:06d}",
				timestamp = start_time + timedelta(seconds = randomiser.randint(0, dx * 24 * 60 * 60)),
				sender = randomiser.choice(senders),
				receiver = randomiser.choice(receivers),
				amount = round(randomiser.uniform(50, 5000), 2),
				status = cast(Status, "SUCCESS" if randomiser.random() < 0.96 else "FAILURE")
			)
		)
		tid += 1
	
	# 5 or more transactions from one sender within ten minutes.
	for number in range(randomiser.randint(5, 15)) :
		txns.append(
			Txn(
				txn_id = f"TXN{tid:06d}",
				timestamp = start_time + timedelta(days = 6, hours = 12) + timedelta(minutes = max(number, 10)),
				sender = "UPI0001",
				receiver = f"BURST{number + 1:04d}",
				amount = round(randomiser.uniform(500, 25000), 2),
				status = "SUCCESS"
			)
		)
		tid += 1
	
	# More than 1 unusually large payments.
	for number in range(randomiser.randint(2, 4)) :
		txns.append(
			Txn(
				txn_id = f"TXN{tid:06d}",
				timestamp = start_time + timedelta(days = 6, hours = 16) + timedelta(minutes = number),
				sender = "UPI0002",
				receiver = f"MERCHANT{number + 1:04d}",
				amount = round(randomiser.uniform(50000, 100000), 2),
				status = "SUCCESS"
			)
		)
		tid += 1
	
	# More than 1 large payments to a new receiver.
	for number in range(randomiser.randint(2, 4)) :
		txns.append(
			Txn(
				txn_id = f"TXN{tid:06d}",
				timestamp = start_time + timedelta(days = 4, hours = 20) + timedelta(minutes = number),
				sender = "UPI0003",
				receiver = f"FIRSTTIME{number + 1:04d}",
				amount = round(randomiser.uniform(75000, 150000), 2),
				status = "SUCCESS"
			)
		)
		tid += 1
	
	# Sorted using insertion sort wrt timestamp order.
	insertion_sort(txns, lambda tx : tx[ "timestamp" ])
	
	output_path = Path(file_path)
	output_path.parent.mkdir(parents = True, exist_ok = True)
	output_file = None
	try :
		output_file = open(output_path, "w", newline = "", encoding = "utf-8")
		writer = csv.writer(output_file)
		writer.writerow(FIELDS)  # write the header row first
		for number, txn in enumerate(txns, start = 1) :
			# write each record row from each field of the txn.
			writer.writerow(
				[
					txn[ "txn_id" ],
					txn[ "timestamp" ].strftime(DATE_FORMAT),
					txn[ "sender" ],
					txn[ "receiver" ],
					f"{txn[ 'amount' ]:.2f}",
					txn[ "status" ],
				]
			)
	finally :
		if output_file is not None : output_file.close()
	
	return len(txns)


def parse_txns( csv_file, err_file ) :
	"""Read CSV rows into dictionaries and write invalid rows to errors.log."""
	txns: list[ Txn ] = [ ]
	txn_id_set = set()
	input_file = None
	error_file = None
	csv_path = Path(csv_file)
	log_path = Path(err_file)
	log_path.parent.mkdir(parents = True, exist_ok = True)
	
	try :
		input_file = open(csv_path, "r", newline = "", encoding = "utf-8")
		error_file = open(log_path, "a", encoding = "utf-8")
		reader = csv.reader(input_file)
		header = next(reader, None)
		if header != FIELDS : raise ValueError("The CSV header is missing or incorrect.")
		
		for line, row in enumerate(reader, start = 2) :
			try :
				if len(row) != len(FIELDS) : raise ValueError("Incorrect number of columns.")
				# create a dictionary object for each record row.
				txn = { field : value.strip() for field, value in zip(FIELDS, row) }
				# convert string to datetime.
				txn[ "timestamp" ] = datetime.strptime(txn[ "timestamp" ], DATE_FORMAT)
				# convert string to float.
				txn[ "amount" ] = float(txn[ "amount" ])
				# convert string to uppercase.
				txn[ "status" ] = txn[ "status" ].upper()
				
				if not txn[ "txn_id" ] or txn[ "txn_id" ] in txn_id_set : raise ValueError("Transaction ID is blank or duplicated.")
				if not txn[ "sender" ] or not txn[ "receiver" ] : raise ValueError("Sender or receiver is blank.")
				if not math.isfinite(txn[ "amount" ]) or txn[ "amount" ] <= 0 : raise ValueError("Amount must be a positive number.")
				if txn[ "status" ] not in get_args(Status) : raise ValueError("Status must be SUCCESS or FAILURE.")
				
				txn_id_set.add(txn[ "txn_id" ])
				txns.append(Txn(**txn))
			except (ValueError, TypeError, OverflowError) as error :
				error_file.write(f"Line {line}: {error}. Data: {row}\n")
	
	except (OSError, csv.Error, ValueError) as error :
		if error_file is not None :
			error_file.write(f"File error: {error}\n")
		else :
			raise
	finally :
		if input_file is not None : input_file.close()
		if error_file is not None : error_file.close()
	
	return txns


class DailyTotal(TypedDict) :
	count: int
	success_amount: float
	failed_amount: float


def calculate_summary( txns: list[ Txn ] ) :
	daily_totals: dict[ date, DailyTotal ] = { }
	receiver_totals: dict[ str, float ] = { }
	status_counts: dict[ Status, int ] = { status : 0 for status in get_args(Status) }  # initialise all statuses with zero.
	hour_counts = { hour : 0 for hour in range(24) }  # initialise all hours 0-23 with zero.
	
	for txn in txns :
		day = txn[ "timestamp" ].date()
		# initialise 'day' fields if not present, to prevent errors.
		if day not in daily_totals : daily_totals[ day ] = DailyTotal(count = 0, success_amount = 0.0, failed_amount = 0.0)
		
		daily_totals[ day ][ "count" ] += 1  # count of that day increments by 1
		status_counts[ txn[ "status" ] ] += 1  # SUCCESS or FAILURE increments by 1
		hour_counts[ txn[ "timestamp" ].hour ] += 1  # hour increments by 1
		
		# if txn status is SUCCESS then add the txn amount to daily totals and receiver totals.
		# if FAILURE then add the txn amount to failed totals.
		if txn[ "status" ] == "SUCCESS" :
			daily_totals[ day ][ "success_amount" ] += txn[ "amount" ]
			receiver_totals[ txn[ "receiver" ] ] = receiver_totals.get(txn[ "receiver" ], 0.0) + txn[ "amount" ]
		else :
			daily_totals[ day ][ "failed_amount" ] += txn[ "amount" ]
	
	# daily_totals.items() is a tuple of ( datetime, {count,success_amount,failed_amount} )
	#                                          0                    1
	daily_items = insertion_sort(list(daily_totals.items()), lambda item : item[ 0 ])  # sorted by time
	# receiver_totals.items() is a tuple of ( merchant id, amount )
	#                                             0          1
	receiver_items = insertion_sort(list(receiver_totals.items()), lambda item : item[ 1 ], descending = True)  # sorted by amount
	
	busiest_hours = [ ]
	busiest_count = 0
	for hour, count in hour_counts.items() :
		if count > busiest_count :
			busiest_count = count
			busiest_hours = [ hour ]
		elif count == busiest_count and count > 0 :
			busiest_hours.append(hour)
	
	total = len(txns)
	success_rate = status_counts[ "SUCCESS" ] / total * 100 if total else 0
	failure_rate = status_counts[ "FAILURE" ] / total * 100 if total else 0
	
	return {
		"total"         : total,
		"success_count" : status_counts[ "SUCCESS" ],
		"failed_count"  : status_counts[ "FAILURE" ],
		"success_rate"  : success_rate,
		"failure_rate"  : failure_rate,
		"daily_totals"  : [ { "date" : day, **values } for day, values in daily_items ],
		"top_receivers" : [ { "name" : name, "amount" : amount } for name, amount in receiver_items[ :10 ] ],
		"busiest_hours" : [ f"{hour:02d}:00–{(hour + 1) % 24:02d}:00" for hour in busiest_hours ],
		"busiest_count" : busiest_count,
	}


def find_suspicious_txns( txns: list[ Txn ] ) :
	"""Apply the three project rules and return alerts in descending risk order."""
	sender_amounts: dict[ str, list[ float ] ] = { }
	for txn in txns :
		sender_amounts.setdefault(txn[ "sender" ], list()).append(txn[ "amount" ])
	
	# calculate mean and standard deviation of amounts for each sender.
	sender_statistics = { }
	for sender, amounts in sender_amounts.items() :
		mean = sum(amounts) / len(amounts)
		variance = sum((amount - mean) ** 2 for amount in amounts) / len(amounts)
		sender_statistics[ sender ] = { "mean" : mean, "sd" : math.sqrt(variance) }
	
	chronological: list[ Txn ] = insertion_sort(txns, lambda tx : tx[ "timestamp" ])
	sender_windows = { }
	sender_receivers = { }
	flagged = { }
	
	for txn in chronological :
		txn_id = txn[ "txn_id" ]
		sender = txn[ "sender" ]
		if txn_id not in flagged :
			flagged[ txn_id ] = {
				**txn,
				"risk_score" : 0,
				"risk_level" : "",
				"reasons"    : [ ],
			}
		
		alert = flagged[ txn_id ]
		statistics = sender_statistics[ sender ]
		std_dev = statistics[ "sd" ]
		
		# rule 1: unusually high txn amount
		if std_dev > 0 :
			z_score = (txn[ "amount" ] - statistics[ "mean" ]) / std_dev
			if z_score > 3 :
				alert[ "risk_score" ] += 40
				alert[ "reasons" ].append(f"Amount is unusually high for this sender (z-score: {z_score:.2f}).")
		
		# rule 2: rapid transactions within a 10-minute window
		# calculate the time difference between the current transaction and the oldest recorded transaction.
		# remove timestamps that are older than the current transaction's 10-minute window.
		recent = sender_windows.setdefault(sender, deque())
		while recent and txn[ "timestamp" ] - recent[ 0 ] > timedelta(minutes = 10) :
			recent.popleft()
		# then add the current transaction timestamp to the end of the queue.
		recent.append(txn[ "timestamp" ])
		
		if len(recent) > 5 :
			alert[ "risk_score" ] += 35
			alert[ "reasons" ].append(f"More than five transactions from this sender within ten minutes ({len(recent)} found).")
		
		receivers = sender_receivers.setdefault(sender, set())
		
		# rule 3: first-time receiver with a large amount
		# the sender has never previously transacted with this receiver (according to the recorded history) and
		# transaction amount is at least 10,000.
		if txn[ "receiver" ] not in receivers and txn[ "amount" ] >= 10000 :
			alert[ "risk_score" ] += 25
			alert[ "reasons" ].append(f"First transaction to this receiver with an amount of at least ₹{10000:,.0f}.")
		receivers.add(txn[ "receiver" ])
	
	alerts = [ ]
	for alert in flagged.values() :
		if alert[ "risk_score" ] > 0 :
			if alert[ "risk_score" ] >= 70 :
				alert[ "risk_level" ] = "HIGH"
			elif alert[ "risk_score" ] >= 40 :
				alert[ "risk_level" ] = "MEDIUM"
			else :
				alert[ "risk_level" ] = "LOW"
			alerts.append(alert)
	
	return insertion_sort(alerts, lambda al : al[ "risk_score" ], descending = True)


def export_flagged_txns( alerts, output_file: TextIO | None = None ) :
	"""Write flagged transactions as CSV and return its UTF-8 text when no file is supplied."""
	created_output = output_file is None
	if output_file is None : output_file = StringIO(newline = "")
	
	writer = csv.writer(output_file, lineterminator = "\n")
	writer.writerow(FLAGGED_TXN_FIELDS)
	for alert in alerts :
		writer.writerow(
			[
				alert[ "txn_id" ],
				alert[ "timestamp" ].strftime(DATE_FORMAT),
				alert[ "sender" ],
				alert[ "receiver" ],
				f"{alert[ 'amount' ]:.2f}",
				alert[ "status" ],
				alert[ "risk_score" ],
				alert[ "risk_level" ],
				" | ".join(alert[ "reasons" ]),
			]
		)
	
	return output_file.getvalue() if created_output else None
