import sqlite3

def init_db():
    # compliance_guard.db adında bir veritabanı dosyası oluşturur
    conn = sqlite3.connect('compliance_guard.db')
    cursor = conn.cursor()
    
    # Audit Trail: Her adımın kaydı
    cursor.execute('''CREATE TABLE IF NOT EXISTS audit_trail 
                      (id INTEGER PRIMARY KEY, timestamp TEXT, user_id TEXT, 
                       action TEXT, result TEXT, details TEXT)''')
    
    # Alerts: Kritik uyarıların düştüğü yer
    cursor.execute('''CREATE TABLE IF NOT EXISTS alerts 
                      (id INTEGER PRIMARY KEY, severity TEXT, message TEXT, timestamp TEXT)''')
    
    conn.commit()
    conn.close()
    print("🗄️ Veritabanı ve tablolar hazır.")