from pathlib import Path

from django.http import FileResponse, Http404, HttpResponse, HttpResponseRedirect
from django.shortcuts import render
from django.urls import reverse

from .core import export_flagged_txns, generate_txns, calculate_summary, find_suspicious_txns, parse_txns

BASE_DIR = Path(__file__).resolve().parent.parent
CSV_FILE = BASE_DIR / "data" / "transactions.csv"
ERROR_FILE = BASE_DIR / "logs" / "errors.log"


def home(request):
    generated = CSV_FILE.exists()
    count = 0
    if generated:
        file_handle = None
        try:
            file_handle = open(CSV_FILE, "r", encoding="utf-8")
            count = max(sum(1 for line in file_handle) - 1, 0)
        finally:
            if file_handle is not None:
                file_handle.close()
    return render(request, "analyser/home.html", {"generated": generated, "txn_count": count})


def generate_csv(request):
    if request.method != "POST":
        return HttpResponseRedirect(reverse("home"))
    generate_txns(CSV_FILE)
    return HttpResponseRedirect(reverse("home"))


def download_csv(request):
    if not CSV_FILE.exists():
        raise Http404("Generate the CSV file first.")
    return FileResponse(open(CSV_FILE, "rb"), as_attachment=True, filename="transactions.csv")


def download_flagged_csv(request):
    if not CSV_FILE.exists():
        raise Http404("Generate the CSV file first.")

    alerts = find_suspicious_txns(parse_txns(CSV_FILE, ERROR_FILE))
    response = HttpResponse("\ufeff" + export_flagged_txns(alerts), content_type="text/csv; charset=utf-8")
    response["Content-Disposition"] = 'attachment; filename="flagged_transactions.csv"'
    return response


def analyse(request):
    if request.method != "POST" or not CSV_FILE.exists():
        return HttpResponseRedirect(reverse("home"))

    txns = parse_txns(CSV_FILE, ERROR_FILE)
    summary = calculate_summary(txns)
    alerts = find_suspicious_txns(txns)

    return render(request, "analyser/home.html", {
        "generated": True,
        "txn_count": summary["total"],
        "analysis_done": True,
        "summary": summary,
        "alerts": alerts,
        "valid_count": len(txns),
        "flagged_count": len(alerts),
        "has_errors": ERROR_FILE.exists() and ERROR_FILE.stat().st_size > 0,
    })


def clear(request):
    if request.method == "POST":
        for file_path in [CSV_FILE, ERROR_FILE]:
            if file_path.exists():
                file_path.unlink()
    return HttpResponseRedirect(reverse("home"))
