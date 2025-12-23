from flask_wtf import FlaskForm
from wtforms import StringField, FileField, SubmitField
from wtforms.validators import DataRequired
from flask_wtf.file import FileAllowed, FileRequired

class VideoForm(FlaskForm):
    titulo = StringField("Titulo", validators=[])
    video = FileField("Vídeo", validators=[FileRequired(), FileAllowed(['mp4', 'mkv', 'webm'], "Tipo de arquivo não permitido!")])
    legenda = FileField("Legenda", validators=[FileRequired(), FileAllowed(['srt', 'ass'], "Tipo de arquivo não permitido!")])
    submit = SubmitField("Enviar")
    
