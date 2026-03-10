class ComplianceRules:
    @staticmethod
    def kyc_check(user_data):
        """Müşterini Tanı (KYC) Kuralları"""
        errors = []
        if user_data.get('age', 0) < 18:
            errors.append("Reşit değil (18 yaş altı)")
        if user_data.get('annual_income', 0) < 15000:
            errors.append("Düşük gelir sınırı")
        return len(errors) == 0, errors

    @staticmethod
    def aml_check(transactions):
        """Kara Para Aklamayı Önleme (AML) Kuralları"""
        alerts = []
        for tx in transactions:
            if tx['amount'] > 50000:
                alerts.append(f"Yüksek tutarlı işlem tespit edildi: {tx['amount']}")
        return len(alerts) == 0, alerts

    @staticmethod
    def gdpr_check(user_data):
        """Veri Gizliliği (GDPR) Kuralları"""
        if not user_data.get('data_sharing_approved', False):
            return False, ["Veri işleme izni eksik"]
        return True, []