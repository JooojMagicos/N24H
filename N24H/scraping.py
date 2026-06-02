import os
import django
import requests
import traceback
from bs4 import BeautifulSoup
from urllib.parse import urljoin
from django.core.files.base import ContentFile

os.environ.setdefault("DJANGO_SETTINGS_MODULE", "N24H.settings")  # jokes on you professor, eu carreguei os dados antes de vc pedir HA HA
django.setup()

from N24H2026.models import Categoria, Carro, Piloto, Equipe  

BASE = "https://www.24h-rennen.de"
URL = f"{BASE}/en/participants/"
HEADERS = {
    "User-Agent": ("Mozilla/5.0 (Windows NT 10.0; Win64; x64) "
                   "AppleWebKit/537.36 (KHTML, like Gecko) Chrome/124.0 Safari/537.36"),
    "Accept-Language": "en-US,en;q=0.9",
}


def baixar(url, binario=False):
    r = requests.get(url, headers=HEADERS, timeout=30)
    r.raise_for_status()
    return r.content if binario else r.text


def parse_pilotos(td):
    pilotos = []
    for span in td.find_all("span", class_="mobhide"):
        prev = span.previous_sibling
        while prev is not None and (getattr(prev, "name", None) == "br"
                                    or (isinstance(prev, str) and not prev.strip())):
            prev = prev.previous_sibling
        if isinstance(prev, str):
            nome = prev.strip()
        elif prev is not None:
            nome = prev.get_text(strip=True)
        else:
            nome = ""
        nac_raw = span.get_text(strip=True).strip("()")
        nacionalidade = nac_raw.split(",")[-1].strip() if nac_raw else ""
        if nome:
            if "," in nome:
                sobrenome, primeiro = nome.split(",", 1)
                nome = f"{primeiro.strip()} {sobrenome.strip()}"
            pilotos.append((nome, nacionalidade))
    return pilotos


def parse(html):
    soup = BeautifulSoup(html, "html.parser")
    equipes = []
    for tr in soup.select("tr.teilnehmerliste"):
        tds = tr.find_all("td", recursive=False)
        if len(tds) < 6:
            continue
        try:
            numero = int(tds[0].get_text(strip=True))
        except ValueError:
            numero = 0
        categoria = tds[2].get_text(strip=True)
        td_equipe = tds[4]
        b = td_equipe.find("b")
        nome_equipe = b.get_text(strip=True) if b else ""
        pilotos = parse_pilotos(td_equipe)
        carro_nome = tds[6].get_text(strip=True) if len(tds) >= 7 else tds[5].get_text(strip=True)
        foto_url = None
        for td in tds[5:]:
            img = td.find("img")
            if img and img.get("src"):
                foto_url = urljoin(BASE, img["src"])
                break
        equipes.append({
            "categoria": categoria, "numero": numero, "equipe": nome_equipe,
            "carro": carro_nome, "pilotos": pilotos, "foto_url": foto_url,
        })
    return equipes


def salvar(equipes):
    salvos = 0
    for d in equipes:
        if not d["equipe"]:
            continue
        try:
            cat_nome = (d["categoria"] or "?")[:8]   # Categoria.nome = max_length=8
            categoria, _ = Categoria.objects.get_or_create(nome=cat_nome)

            carro, _ = Carro.objects.get_or_create(nome=d["carro"] or "Desconhecido")

            equipe, _ = Equipe.objects.get_or_create(
                numero=d["numero"], defaults={"nome": d["equipe"], "carro": carro})
            equipe.nome = d["equipe"]
            equipe.carro = carro

            if d["foto_url"]:
                try:
                    conteudo = ContentFile(baixar(d["foto_url"], binario=True))
                    equipe.foto.save(f'equipe_{d["numero"]}.jpg', conteudo, save=False)
                except Exception as e:
                    print(f"  (falha foto #{d['numero']}: {e})")

            equipe.save()
            equipe.categorias.set([categoria])

            equipe.pilotos.clear()
            for nome_piloto, nac in d["pilotos"]:
                piloto, _ = Piloto.objects.get_or_create(
                    nome=nome_piloto, defaults={"nacionalidade": nac})
                if nac and not piloto.nacionalidade:
                    piloto.nacionalidade = nac
                    piloto.save()
                equipe.pilotos.add(piloto)

            salvos += 1
            print(f'OK #{d["numero"]} {d["equipe"]} — {len(d["pilotos"])} pilotos')
        except Exception:
            print(f'ERRO na equipe {d.get("equipe")!r}:')
            traceback.print_exc()
    print(f"\n>>> {salvos} equipes salvas.")


# SEM if __name__ — roda dire
html = baixar(URL)
equipes = parse(html)
print(f"{len(equipes)} equipes encontradas\n")
salvar(equipes)
print("Total no banco:", Equipe.objects.count())