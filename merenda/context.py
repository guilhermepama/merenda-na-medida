"""
Context processor: valores de configuração que vários templates mostram
(horário de corte, horário do jantar, validade do código do Telegram) e a data de hoje.
Registrado em settings.TEMPLATES → OPTIONS → context_processors.
"""
from django.conf import settings
from django.utils import timezone


def regras(request):
    return {
        "HORARIO_CORTE": settings.HORARIO_CORTE,
        "HORARIO_JANTAR": settings.HORARIO_JANTAR,
        "VINCULO_VALIDADE_MINUTOS": settings.VINCULO_VALIDADE_MINUTOS,
        "hoje": timezone.localdate(),
    }
