"""Atualiza a seção "Atividade recente" dos READMEs do perfil.

Lê os repositórios públicos do usuário pela API REST do GitHub e reescreve apenas o
trecho entre os marcadores ATIVIDADE:INICIO e ATIVIDADE:FIM. Só usa a biblioteca
padrão do Python. Se a API falhar, o script encerra com erro e não toca nos arquivos,
então a última versão publicada continua no ar (alternativa estática).

Uso:
    python scripts/atividade.py            # consulta a API
    python scripts/atividade.py dados.json # usa um arquivo local (teste)
"""
import json
import os
import re
import sys
import urllib.request
from datetime import datetime, timezone

USUARIO = os.environ.get("PERFIL_USUARIO", "rgoliveira-dev")
LIMITE = 5
IGNORAR = {USUARIO.lower()}  # o próprio repositório do perfil
ARQUIVOS = {"README.md": "pt", "README.en.md": "en"}
INICIO, FIM = "<!-- ATIVIDADE:INICIO -->", "<!-- ATIVIDADE:FIM -->"
MESES = {
    "pt": ["jan", "fev", "mar", "abr", "mai", "jun", "jul", "ago", "set", "out", "nov", "dez"],
    "en": ["Jan", "Feb", "Mar", "Apr", "May", "Jun", "Jul", "Aug", "Sep", "Oct", "Nov", "Dec"],
}


def buscar_repos():
    url = f"https://api.github.com/users/{USUARIO}/repos?type=owner&sort=pushed&per_page=100"
    req = urllib.request.Request(url, headers={
        "Accept": "application/vnd.github+json",
        "X-GitHub-Api-Version": "2022-11-28",
        "User-Agent": f"{USUARIO}-profile-readme",
    })
    token = os.environ.get("GITHUB_TOKEN")
    if token:
        req.add_header("Authorization", f"Bearer {token}")
    with urllib.request.urlopen(req, timeout=30) as resp:
        return json.load(resp)


def selecionar(repos):
    validos = [
        r for r in repos
        if not r.get("fork") and not r.get("private") and not r.get("archived")
        and r["name"].lower() not in IGNORAR
    ]
    validos.sort(key=lambda r: r["pushed_at"], reverse=True)
    return validos[:LIMITE]


def data(iso, idioma):
    d = datetime.strptime(iso, "%Y-%m-%dT%H:%M:%SZ")
    mes = MESES[idioma][d.month - 1]
    return f"{d.day} {mes} {d.year}" if idioma == "pt" else f"{mes} {d.day}, {d.year}"


def montar(repos, idioma):
    rot = "atualizado em" if idioma == "pt" else "updated"
    sem = "sem linguagem principal" if idioma == "pt" else "no main language"
    linhas = []
    for r in repos:
        lang = r.get("language") or sem
        linhas.append(f"- [`{r['name']}`]({r['html_url']}) · {lang} · {rot} {data(r['pushed_at'], idioma)}")
    return "\n".join(linhas)


def aplicar(caminho, corpo, idioma):
    with open(caminho, encoding="utf-8") as fh:
        texto = fh.read()
    padrao = re.compile(re.escape(INICIO) + r"\n(.*?)\n" + re.escape(FIM), re.S)
    m = padrao.search(texto)
    if not m:
        raise SystemExit(f"Marcadores não encontrados em {caminho}")
    atual = re.sub(r"\n<sub>.*?</sub>$", "", m.group(1), flags=re.S).strip()
    if atual == corpo.strip():
        return False  # nada mudou: não gera commit
    hoje = datetime.now(timezone.utc).strftime("%Y-%m-%dT%H:%M:%SZ")
    nota = ("Lista gerada pela API pública do GitHub em " if idioma == "pt"
            else "Generated from the public GitHub API on ") + data(hoje, idioma) + "."
    novo = f"{INICIO}\n{corpo}\n\n<sub>{nota}</sub>\n{FIM}"
    with open(caminho, "w", encoding="utf-8") as fh:
        fh.write(texto[:m.start()] + novo + texto[m.end():])
    return True


def main():
    raiz = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))
    if len(sys.argv) > 1:
        with open(sys.argv[1], encoding="utf-8") as fh:
            repos = json.load(fh)
    else:
        repos = buscar_repos()
    escolhidos = selecionar(repos)
    if not escolhidos:
        raise SystemExit("Nenhum repositório público encontrado; arquivos mantidos.")
    for nome, idioma in ARQUIVOS.items():
        caminho = os.path.join(raiz, nome)
        if os.path.exists(caminho):
            mudou = aplicar(caminho, montar(escolhidos, idioma), idioma)
            print(f"{nome}: {'atualizado' if mudou else 'sem mudanças'}")


if __name__ == "__main__":
    main()
