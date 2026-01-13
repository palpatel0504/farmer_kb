from db import init_db, get_db

print("Seeding database...")

init_db()
conn = get_db()
cursor = conn.cursor()

data = [
    ("website not working", "Please use the alternate portal: https://ekcc.nabard.org/"),
    ("state not in dropdown", "Select a nearby state or district and proceed."),
    ("Is e-Sign compulsory / can it be skipped","e-Sign is mandatory; application will move forward only after successful e-Sign and farmer acceptance"),
    ("Aadhaar already linked with another farmer","Aadhaar can be linked only once; send request mail through HO for correction or delinking"),
    ("Aadhaar linking failed / authentication errors","Retry Aadhaar authentication after some time; ensure correct Aadhaar details and active linked mobile number"),
    ("OTP not received / Aadhaar OTP issues","Ensure Aadhaar-linked mobile number is active; if OTP still fails, retry after some time or update Aadhaar mobile at UIDAI center"),
    ("kyc not happening", "Skip KYC for now and continue registration. KYC can be completed later."),
    ("Crop not displaying / crop selection issues","Crop list is controlled by validation rules; report missing crops to technical team for DB update"),
    ("Document upload mandatory or not","Document upload depends on loan type and system validation"),
    ("Reports missing Region/District data","Report configuration issue; escalate to technical team through HO"),
    ("Wrong loan account number during disbursement","Disbursement errors due to wrong loan number must be corrected via HO"),
    ("How to reject submitted application for correction","Send mail through HO requesting rejection for correction"),
    ("Branch not visible in EKCC portal","Branch visibility depends on EKCC configuration; escalate through HO for activation"),
    ("Inter-crop / second crop entry problem","Inter-crop selection is restricted due to validation; identify affected crops and report for DB-level change"),
    ("Unable to proceed during farmer registration", "Please refresh the page and try again"),
    ("Sanction amount mismatch / automatic increase","Loan limit is auto-calculated yearly; global limit logic cannot be manually overridden")


]

cursor.executemany(
    "INSERT INTO queries (issue, solution) VALUES (?, ?)",
    data
)

conn.commit()
conn.close()

print("Database seeded successfully")
