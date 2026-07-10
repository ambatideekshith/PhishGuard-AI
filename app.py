from flask import Flask, render_template, request, send_file

# Database
from database import db, ScanHistory

# Security Modules
from modules.ai_detector import predict_url
from modules.virustotal import check_url
from modules.report_generator import create_report
from modules.email_analyzer import analyze
from modules.qr_scanner import scan


app = Flask(__name__)


# -----------------------------
# DATABASE CONFIG
# -----------------------------

app.config["SQLALCHEMY_DATABASE_URI"] = "sqlite:///database.db"

app.config["SQLALCHEMY_TRACK_MODIFICATIONS"] = False


db.init_app(app)


with app.app_context():
    db.create_all()



# -----------------------------
# HOME DASHBOARD
# -----------------------------

@app.route("/")
def home():

    return render_template(
        "dashboard.html"
    )



# -----------------------------
# URL PHISHING SCANNER
# -----------------------------

@app.route("/scan", methods=["POST"])
def scan_url():

    url = request.form["url"]


    # AI Detection

    ai_result = predict_url(url)


    # VirusTotal

    vt_result = check_url(url)


    # PDF Report

    report = create_report(
        url,
        ai_result
    )


    # Save History

    history = ScanHistory(

        url=url,

        result=ai_result

    )


    db.session.add(history)

    db.session.commit()


    return render_template(

        "result.html",

        url=url,

        result=ai_result,

        vt=vt_result,

        report=report

    )



# -----------------------------
# SCAN HISTORY
# -----------------------------

@app.route("/history")
def history():


    scans = ScanHistory.query.order_by(

        ScanHistory.id.desc()

    ).all()


    return render_template(

        "history.html",

        scans=scans

    )



# -----------------------------
# EMAIL HEADER ANALYZER
# -----------------------------

@app.route("/email", methods=["POST"])
def email_scan():


    header = request.form["header"]


    result = analyze(header)


    return render_template(

        "result.html",

        url="Email Header",

        result=result,

        vt="Not Applicable",

        report=""

    )



# -----------------------------
# QR PHISHING SCANNER
# -----------------------------

@app.route("/qr", methods=["POST"])
def qr_scan():


    image = request.files["qr"]


    path = "qr_upload.png"


    image.save(path)


    qr_result = scan(path)


    ai_result = predict_url(

        qr_result

    )


    return render_template(

        "result.html",

        url=qr_result,

        result=ai_result,

        vt="QR Scan",

        report=""

    )



# -----------------------------
# DOWNLOAD PDF
# -----------------------------

@app.route("/download")
def download_report():


    return send_file(

        "reports/report.pdf",

        as_attachment=True

    )



# -----------------------------
# START SERVER
# -----------------------------

if __name__ == "__main__":


    app.run(

        host="0.0.0.0",

        port=5000,

        debug=True

    )
