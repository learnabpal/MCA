# 1: Basic Statistical Calculator


class Statistics:
    def __init__(self, nums):
        self.nums = nums

    def calculate_sum(self):
        return sum(self.nums)

    def calculate_mean(self):
        return self.calculate_sum() / len(self.nums)

    def find_maximum(self):
        return max(self.nums)

    def find_minimum(self):
        return min(self.nums)

    def calculate_range(self):
        return self.find_maximum() - self.find_minimum()


data = Statistics([10, 20, 30, 40, 50])

if len(data.nums) == 0:
    print("Dataset is empty")
else:
    print("Sum:", data.calculate_sum())
    print("Mean:", round(data.calculate_mean(), 4))
    print("Maximum:", data.find_maximum())
    print("Minimum:", data.find_minimum())
    print("Range:", data.calculate_range())


print()
print()
# 2: Measures of Central Tendency


class Dataset:
    def __init__(self, values):
        self.values = values


class CentralTendency(Dataset):
    def __init__(self, values):
        super().__init__(values)

    def calculate_mean(self):
        if len(self.values) == 0:
            return None
        return sum(self.values) / len(self.values)

    def calculate_median(self):
        if len(self.values) == 0:
            return None

        sorted_values = sorted(self.values)
        n = len(sorted_values)
        mid = n // 2

        if n % 2 == 0:
            return (sorted_values[mid - 1] + sorted_values[mid]) / 2
        else:
            return sorted_values[mid]

    def calculate_mode(self):
        if len(self.values) == 0:
            return None

        freqs = {}

        for value in self.values:
            freqs[value] = freqs.get(value, 0) + 1

        max_freq = max(freqs.values())

        if max_freq == 1:
            return "No mode"

        modes = [v for v, f in freqs.items() if f == max_freq]

        return modes


data = CentralTendency([10, 20, 20, 30, 40])

print("Mean:", round(data.calculate_mean(), 4))
print("Median:", data.calculate_median())
print("Mode:", data.calculate_mode()[0])


print()
print()
# 3: Variance and Standard Deviation


class MeanCalculator:
    def __init__(self, values):
        self.values = values

    def calculate_mean(self):
        if len(self.values) == 0:
            return None

        return sum(self.values) / len(self.values)


class Dispersion(MeanCalculator):
    def __init__(self, values):
        super().__init__(values)

    def calculate_var(self):
        if len(self.values) == 0:
            return None

        mean = self.calculate_mean()
        sq_dev = 0

        for v in self.values:
            sq_dev += (v - mean) ** 2

        return sq_dev / len(self.values)

    def calculate_sd(self):
        var = self.calculate_var()

        if var is None:
            return None

        return var**0.5


data = Dispersion([2, 4, 6, 8, 10])

print("Mean:", round(data.calculate_mean(), 4))
print("Variance:", round(data.calculate_var(), 4))
print("Standard Deviation:", round(data.calculate_sd(), 4))


print()
print()
# 4: Student Marks Analysis


class Student:
    def __init__(self, name, roll, marks):
        self.name = name
        self.roll = roll
        self.marks = marks


class ResultAnalysis(Student):
    def __init__(self, name, roll, marks):
        super().__init__(name, roll, marks)

    def calculate_total(self):
        return sum(self.marks)

    def calculate_avg(self):
        if len(self.marks) == 0:
            return None

        return self.calculate_total() / len(self.marks)

    def highest_marks(self):
        if len(self.marks) == 0:
            return None

        return max(self.marks)

    def lowest_marks(self):
        if len(self.marks) == 0:
            return None

        return min(self.marks)

    def calculate_sd(self):
        if len(self.marks) == 0:
            return None

        mean = self.calculate_avg()
        sq_dev = 0

        for m in self.marks:
            sq_dev += (m - mean) ** 2

        var = sq_dev / len(self.marks)

        return var**0.5


student = ResultAnalysis("Rahul", 101, [70, 80, 90, 60, 50])

print("Name:", student.name)
print("Roll Number:", student.roll)

print("Total Marks:", student.calculate_total())
print("Average Marks:", round(student.calculate_avg(), 4))
print("Highest Marks:", student.highest_marks())
print("Lowest Marks:", student.lowest_marks())
print("Standard Deviation:", round(student.calculate_sd(), 4))
