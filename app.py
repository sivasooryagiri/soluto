from flask import Flask, render_template,redirect
from flask import request, jsonify
import os
import smtplib

app = Flask(__name__)

@app.route("/")
def home():
    return render_template("index.html")

@app.route("/Digital-Marketing")
def digital_marketing():
    return render_template("digitalmarketing.html")

@app.route("/Web-and-Ecomerce")
def web_ecom():
    return render_template("web.html")

@app.route("/Creative-Media-Production")
def cre_med():
    return render_template("creative-media.html")

@app.route("/Consulting-Bi")
def consulting():
    return render_template("consulting.html")

@app.route("/Payment-Policy")
def payment():
    return render_template("pay.html")

@app.route("/Terms-of-Service")
def terms():
    return render_template("terms.html")

@app.route("/Portfolio")
def portfolio():
    return render_template("under-dev.html")

@app.route("/Blog")
def blog():
    return render_template("under-dev.html")

@app.route("/About-Soluto")
def about():
    return render_template("about.html")

@app.route("/Work-With-Us")
def workwithus():
    return render_template("work-with-us.html")



#Form contact us


@app.route("/submit", methods=["POST"])
def submit():
    try:
        # --- Collect form data ---
        name = request.form.get("name")
        email = request.form.get("email")
        phone = request.form.get("phone")
        service = request.form.get("service")
        date = request.form.get("date")   # new field
        time_slot = request.form.get("time_slot")
        message = request.form.get("message")

        # --- Format email ---
        subject = "New Consultation Request"
        body = f"""
        You have a new consultation request:

        Name: {name}
        Email: {email}
        Phone: {phone}
        Service: {service}
        Preferred Date: {date}
        Preferred Time Slot: {time_slot}

        Message:
        {message}
        """

        # --- Credentials (set in environment variables) ---
        sender_email = os.getenv("EMAIL_USER")
        sender_password = os.getenv("EMAIL_PASS")  # Gmail App Password
        receiver_email = "sivasooryagiri@gmail.com"

        # --- Send email ---
        with smtplib.SMTP("smtp.gmail.com", 587) as server:
            server.starttls()
            server.login(sender_email, sender_password)
            server.sendmail(sender_email, receiver_email, f"Subject:{subject}\n\n{body}")

        return jsonify({"status": "success", "message": "Request sent via email!"})

    except Exception as e:
        return jsonify({"status": "error", "message": str(e)}), 500



# work with us 



@app.route("/work-with-us-submit", methods=["POST"])
def work_with_us_submit():
    try:
        # Collect form data
        name = request.form.get("name")
        email = request.form.get("email")
        role = request.form.get("role")
        other_role = request.form.get("other_role")
        resume_link = request.form.get("resume_link")
        portfolio_link = request.form.get("portfolio_link")
        additional_info = request.form.get("additional_info")
        consent = request.form.get("consent")

        # Email setup
        sender_email = os.getenv("EMAIL_USER")
        sender_password = os.getenv("EMAIL_PASS")
        receiver_email = "sivasooryagiri@gmail.com"

        # Email body
        subject = f"New Application from {name}"
        body = f"""
New 'Work With Us' Application

Full Name: {name}
Email: {email}
Role of Interest: {role}
Other Role: {other_role if other_role else "N/A"}
Resume: {resume_link}
Portfolio: {portfolio_link if portfolio_link else "N/A"}
Additional Info: {additional_info if additional_info else "N/A"}
Consent: {consent}
        """

        message = f"Subject: {subject}\n\n{body}"

        # Send via Gmail
        server = smtplib.SMTP("smtp.gmail.com", 587)
        server.starttls()
        server.login(sender_email, sender_password)
        server.sendmail(sender_email, receiver_email, message)
        server.quit()

        return redirect("/?msg=Application+submitted+successfully")

    except Exception as e:
        print("Error:", e)
        return redirect("/?msg=Failed+to+submit+application")



# if __name__ == "__main__":
#     app.run(debug=True)
application = app