from app import app
from flask import render_template
from .forms import VideoForm
from werkzeug.utils import secure_filename
import os
import threading
from .utils import gerar_card

@app.route('/', methods=['GET', 'POST'])
def index():
    form = VideoForm()
    if form.validate_on_submit():
        video = form.video.data
        video_nome = secure_filename(video.filename)
        caminho = os.path.join(app.config['UPLOAD_FOLDER'], video_nome)
        video.save(caminho)

        legenda = form.legenda.data
        legenda_nome = secure_filename(legenda.filename)
        legenda.save(os.path.join(app.config['UPLOAD_FOLDER'], legenda_nome))
        
        t = threading.Thread(target=gerar_card, args=(video_nome, legenda_nome,))
        t.start()

    return render_template('index.html', form=form)