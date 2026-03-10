import sqlite3
from datetime import datetime
from rules_engine import ComplianceRules
from database import init_db

class SentinelApp:
    def __init__(self):
        # Önce DB'yi hazırla
        init_db()
        self.db_path = 'compliance_guard.db'

    def run_check(self, user_id, user_data, transactions):
        print(f"\n🔍 [SENTINEL] Checking Compliance for User: {user_id}")
        
        # 1. Kuralları Çalıştır
        kyc_ok, kyc_errors = ComplianceRules.kyc_check(user_data)
        aml_ok, aml_alerts = ComplianceRules.aml_check(transactions)
        gdpr_ok, gdpr_errors = ComplianceRules.gdpr_check(user_data)

        # 2. Karar Mekanizması
        final_status = "APPROVED" if (kyc_ok and aml_ok and gdpr_ok) else "REJECTED/FLAGGED"
        all_details = f"KYC: {kyc_errors} | AML: {aml_alerts} | GDPR: {gdpr_errors}"

        # 3. Veritabanına Kaydet (Audit Trail)
        self.save_to_audit(user_id, "FINAL_ASSESSMENT", final_status, all_details)

        # 4. Kritik Alarmları Alerts Tablosuna At
        if not aml_ok:
            self.save_alert("HIGH", f"AML Violation for {user_id}: {aml_alerts}")

        print(f"✅ Result: {final_status}")
        return final_status

    def save_to_audit(self, user_id, action, result, details):
        conn = sqlite3.connect(self.db_path)
        cursor = conn.cursor()
        cursor.execute("INSERT INTO audit_trail (timestamp, user_id, action, result, details) VALUES (?,?,?,?,?)",
                       (datetime.now().strftime("%Y-%m-%d %H:%M:%S"), user_id, action, result, details))
        conn.commit()
        conn.close()

    def save_alert(self, severity, message):
        conn = sqlite3.connect(self.db_path)
        cursor = conn.cursor()
        cursor.execute("INSERT INTO alerts (severity, message, timestamp) VALUES (?,?,?)",
                       (severity, message, datetime.now().strftime("%Y-%m-%d %H:%M:%S")))
        conn.commit()
        conn.close()

# --- SİMÜLASYON (TEST ETMEK İÇİN) ---
if __name__ == "__main__":
    app = SentinelApp()
    
    # Örnek Müşteri Verisi
    test_user = {'age': 25, 'annual_income': 75000, 'data_sharing_approved': True}
    test_txs = [{'amount': 12000}, {'amount': 65000}] # 65k AML alarmı tetiklemeli!

    app.run_check(user_id="Urtico_001", user_data=test_user, transactions=test_txs)