from django.apps import AppConfig

class JampaOtakusConfig(AppConfig):
    default_auto_field = 'django.db.models.BigAutoField' # <--- Corrigido com "Field"
    name = 'jampa_otakus'