# Video2Anki

Geração automática de flashcards do Anki a partir de vídeos legendados para estudo de idiomas.

---

## Visão Geral

Video2Anki é uma aplicação web local, open-source e minimalista que gera decks do Anki (`.apkg`) a partir de vídeos com legendas, com foco no aprendizado de idiomas por imersão.

O sistema processa automaticamente um vídeo e um arquivo de legenda, extrai trechos curtos de vídeo com base nos timestamps da legenda e gera flashcards que podem ser importados diretamente no Anki.

Todo o processamento ocorre localmente, sem autenticação, sem banco de dados remoto e sem envio de dados para a internet.

---

## Objetivo Principal

Permitir que o usuário:

1. Envie um arquivo de vídeo
2. Envie um arquivo de legenda (`.srt`)
3. Gere automaticamente:

   * trechos de vídeo correspondentes às falas
   * um deck do Anki (`.apkg`) com os vídeos incorporados

---

## Método de Estudo

O projeto segue um modelo de compreensão auditiva com associação de significado, muito comum no estudo de idiomas por imersão.

### Funcionamento

* O sistema utiliza:

  * a primeira faixa de áudio do vídeo
  * a primeira faixa de legenda do arquivo `.srt`
* As frases são extraídas automaticamente da legenda, sem seleção manual.
* Para cada entrada da legenda:

  * um trecho do vídeo é recortado
  * um flashcard é criado no Anki

### Estrutura do Card

* Frente (Front): vídeo no idioma alvo (video)
* Verso (Back): texto da legenda traduzido (idioma nativo)

Exemplo:

* Front: vídeo em japonês
* Back: frase correspondente em português

O objetivo é que o usuário escute o áudio e compreenda o significado, sem depender de texto no front.

---

## Público-Alvo

* Estudantes de idiomas
* Usuários do Anki
* Pessoas que estudam por imersão (listening-first)
* Desenvolvedores interessados em ferramentas educacionais open-source

---
## Fluxo de Funcionamento

1. Usuário acessa a aplicação via navegador
2. Envia um vídeo e um arquivo `.srt`
3. O backend:

   * lê automaticamente a legenda
   * extrai os timestamps
   * utiliza a primeira faixa de áudio
   * recorta os trechos do vídeo
   * converte os clipes para `.webm`
   * gera um deck do Anki
4. O arquivo `.apkg` é disponibilizado na pasta do projeto
5. O usuário importa o deck no Anki

---

## Modelo de Flashcard (Anki)

### Campos

* Video: trecho de vídeo no idioma alvo
* Back: frase (de acordo com a legenda)

## Requisitos

* Python 3.10 ou superior
* FFmpeg instalado e disponível no PATH
* Sistema operacional Linux (testado atualmente apenas em Linux)

Outros sistemas operacionais podem funcionar, mas ainda não foram testados oficialmente.

---

## Como Executar o Projeto

Instale as dependências:

```bash
pip install -r requirements.txt
```

Configure a chave secreta em `config.py`:

```python
SECRET_KEY = "sua-chave-secreta"
```

Execute a aplicação:

```bash
flask --app app run
```

Acesse no navegador:

```
http://127.0.0.1:5000
```

---

## Privacidade e Segurança

* Todo o processamento é feito localmente
* Nenhum dado é enviado para servidores externos
* Nenhuma coleta de informações do usuário
* Aplicação totalmente offline

---

## Licença

Este projeto é distribuído sob a licença MIT.

---

## Contribuições

Contribuições são bem-vindas e incentivadas.

Sugestões, correções e melhorias ajudam o projeto a evoluir continuamente.

---

## Roadmap (Flexível)

* Integração com banco de dados local
* Preview dos clipes antes da geração do deck
* Suporte a outros formatos de legenda
* Melhorias na interface

---

## Filosofia do Projeto

O projeto prioriza:

* Simplicidade
* Clareza
* Processamento local
* Utilidade prática
* Aprendizado técnico
* Espírito open-source
