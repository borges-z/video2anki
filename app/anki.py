import genanki
from .video import gerar_segmentos
from .utils import gerar_pasta
import os
from concurrent.futures import ThreadPoolExecutor
import shutil

deck = genanki.Deck(123456789, "Language Deck")

model = genanki.Model(
    987654332,
    "Video Card Model V33",
    fields=[
        {"name": "Front"},
        {"name": "Back"},
    ],
    templates=[
        {
            "name": "Card 1",
            "qfmt": "{{Front}}",
            "afmt": "{{Front}}<hr>{{Back}}",
        }
    ],
)
def gerar_nota(lista, titulo_video):
    pasta_temporaria = gerar_pasta()
    os.makedirs(pasta_temporaria, exist_ok=True)
    with ThreadPoolExecutor(max_workers=5) as executor:
        futures = []
        for index, elemento in enumerate(lista):
            tempo, trecho = elemento
            futures.append(
                executor.submit(
                    gerar_segmentos,
                    titulo_video,
                    str(tempo[0]),
                    str(tempo[1]),
                    f'clip{index}',
                    pasta_temporaria
                )
            )
        for f in futures:
            f.result()

    for index, elemento in enumerate(lista):
        _, trecho = elemento
        note = genanki.Note(
            model=model,
            fields=[
                f'<video controls preload="metadata" style="max-width:100%;"><source src="clip{index}.webm" type="video/webm"></video>',
                trecho
            ]
        )
        deck.add_note(note)

    pacotinho = genanki.Package(deck)
    pacotinho.media_files = [
        os.path.join(pasta_temporaria, f)
        for f in sorted(os.listdir(pasta_temporaria))
    ]

    pacotinho.write_to_file("deck.apkg")
    shutil.rmtree(pasta_temporaria)