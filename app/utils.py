import random
import string
import ass
import re
from .video import reencode

def limpar_tags(texto):
    return re.sub(r'{\\.*?}', '', texto).replace(r'\N', '\n')

def gerar_pasta():
    return ''.join(random.choices(string.ascii_letters + string.digits, k=10))

def parsin_ass(titulo_legenda):
    with open(f"uploads/{titulo_legenda}", encoding='utf_8_sig') as f:
        doc = ass.parse(f)
    lista = ()
    for evento in doc.events:
        inicio = evento.start
        fim = evento.end
        texto = limpar_tags(evento.text)
        lista += ((inicio, fim), texto),
    return lista

from .anki import gerar_nota
def gerar_card(titulo_video, titulo_legenda):
    lista = parsin_ass(titulo_legenda)
    if titulo_video.endswith('.mkv'):
        reencode(titulo_video, titulo_video.replace('.mkv', '.webm'))
        titulo_video = titulo_video.replace('.mkv', '.webm')
    gerar_nota(lista, titulo_video)

