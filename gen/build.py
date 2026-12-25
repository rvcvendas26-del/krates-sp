#!/usr/bin/env python3
"""Gera as páginas de busca da Krates em ../ (sp.krates.com.br).
Uso: python3 build.py <quantidade_publicada>   (publica as N primeiras da ordem de prioridade)
"""
import os, sys, json, hashlib, re, unicodedata, html, datetime
sys.path.insert(0, os.path.dirname(__file__))
from dados import *

BASE = "https://sp.krates.com.br"
IM = "https://rvcvendas26-del.github.io/despacho/ks27/img/"
SITE = "https://krates.com.br"
FONE = "5511995899456"
OUT = os.path.abspath(os.path.join(os.path.dirname(__file__), ".."))

def slug(s):
    s = unicodedata.normalize("NFKD", s).encode("ascii", "ignore").decode()
    return re.sub(r"[^a-z0-9]+", "-", s.lower()).strip("-")

def h(*a):
    return int(hashlib.md5("|".join(a).encode()).hexdigest(), 16)

def pick(pool, *key, n=1):
    k = h(*key)
    if n == 1:
        return pool[k % len(pool)]
    L = len(pool); st = 7 if L % 7 else 5
    if L % st == 0: st = 1
    out = []
    for i in range(L):
        c = pool[(k + i * st) % L]
        if c not in out: out.append(c)
        if len(out) >= n: break
    return out

def esc(s): return html.escape(s, quote=True)

def wa(msg): return "https://wa.me/%s?text=%s" % (FONE, __import__("urllib.parse").parse.quote(msg))

def local_txt(nome, cidade, tipo):
    if tipo == "cidade": return nome
    if tipo == "zona": return "%s, São Paulo" % nome
    return "%s, %s" % (nome, cidade)

def local_slug(nome, cidade, tipo):
    if tipo == "cidade": return slug(nome)
    return slug(nome) + "-" + slug(cidade)

# ---------------- textos ----------------
TEC = {
 "bordado": ["no bordado, feito ponto a ponto na nossa máquina, com linha de verdade e relevo",
             "bordadas na nossa própria máquina, com relevo que aguenta lavagem atrás de lavagem",
             "com bordado de verdade, que não descasca nem desbota como adesivo"],
 "dtf": ["em DTF, que imprime a arte colorida com todos os detalhes, inclusive degradê e foto",
         "com estampa em DTF, ideal para logo colorida e arte cheia de detalhe",
         "estampadas em DTF, com cor viva e toque macio"],
 "silk": ["em silk screen (serigrafia), ótimo para pedidos maiores com poucas cores",
          "na serigrafia, que dá ótimo resultado em logo de poucas cores e muitas peças",
          "em silk, com tinta firme e acabamento de estamparia"],
 "todas": ["em bordado, DTF ou silk screen: a gente indica a técnica que fica melhor na sua arte",
           "com a técnica certa para a sua logo: bordado para durabilidade, DTF para arte colorida e silk para volume",
           "em bordado, estampa DTF ou serigrafia, do jeito que a sua marca pedir"],
}
MIN = {"bordado": "a partir de 3 peças", "dtf": "a partir de 5 peças", "silk": "a partir de 5 peças",
       "todas": "a partir de 3 peças no bordado (5 na estampa)"}
ABRE = [
 "Procurando {plural} em {local}? A Krates é uma fábrica de personalizados de Guarulhos e faz {plural} {tec}.",
 "A Krates faz {plural} para quem está em {local}, {tec}.",
 "{nomeC} em {local} com quem borda de verdade: a Krates produz {plural} {tec}.",
 "Se você está em {local} e precisa de {plural}, fala com a Krates. Produzimos {tec}.",
 "Em {local}, a Krates entrega {plural} {tec}, com prévia aprovada por você antes de produzir.",
]
SEG_ABRE = [
 "{nomeC} {para} em {local}: {beneficio}.",
 "Quem tem {segp} em {local} pede {plural} na Krates porque {beneficio}.",
 "{plural_c} {para}, em {local}. Na prática, {beneficio}.",
]
PROVA = [
 "Você manda a logo pelo WhatsApp (foto ou print já serve), recebe a prévia e só aprova quando estiver do jeito que quer.",
 "Antes de produzir, a gente te mostra como a sua logo vai ficar na peça. Produção só começa com a sua aprovação.",
 "Não precisa ter arquivo profissional: mande uma foto da logo que a gente prepara para o bordado e te mostra a prévia.",
]
PRAZO = [
 "O prazo é de até 5 dias úteis depois que a arte é aprovada, com nota fiscal em todos os pedidos.",
 "Fica pronto em até 5 dias úteis após a aprovação da arte. Todo pedido sai com nota fiscal.",
 "Depois da arte aprovada, a produção leva até 5 dias úteis. E tem nota fiscal.",
]
ENTREGA = {
 "Guarulhos": ["Você retira em Guarulhos ou recebe no endereço.", "Retirada em Guarulhos ou envio até você."],
 "_": ["Enviamos para {cidade} e para todo o Brasil, ou você retira em Guarulhos.",
       "Atendemos {cidade} com envio, ou retirada na nossa fábrica em Guarulhos."],
}
PAG = ["O pagamento é um sinal para começar e o restante na retirada ou no envio, por Pix ou link.",
       "Você paga um sinal para iniciar e o restante quando o pedido fica pronto, no Pix ou no link."]

FAQ_POOL = {
 "roupa": [
  ("Qual o pedido mínimo de {plural}?", "No bordado, 3 peças, podendo misturar tamanhos. Em estampa colorida (DTF ou silk), a partir de 5 peças."),
  ("Quanto tempo demora para ficar pronto?", "Até 5 dias úteis depois que você aprova a arte. Pedidos grandes têm o prazo combinado no orçamento."),
  ("Vocês atendem {local}?", "Sim. Atendemos {local} com envio, e você também pode retirar na fábrica em Guarulhos."),
  ("Preciso ter a logo em arquivo?", "Não. Uma foto ou print serve: a gente prepara a arte e mostra a prévia antes de produzir."),
  ("Tem nota fiscal?", "Sim, todos os pedidos saem com nota fiscal."),
  ("Qual a diferença entre bordado e DTF?", "O bordado é feito com linha, tem relevo e dura muito. O DTF é uma estampa que reproduz arte colorida com todos os detalhes."),
  ("Dá para colocar um nome diferente em cada peça?", "Dá. Nome, apelido ou função em cada peça do pedido."),
  ("Quanto custa?", "Depende da peça, da quantidade e de onde vai a logo. O bordado no peito já vem incluso, e quanto mais peças, menor o preço. Chama no WhatsApp que passamos o valor."),
  ("Como funciona o pagamento?", "Sinal para começar e o restante na retirada ou no envio, por Pix ou link de pagamento."),
 ],
 "bone": [
  ("Qual o mínimo de {plural}?", "A partir de 3 bonés no bordado."),
  ("Quais modelos de boné vocês fazem?", "Dad hat (aba curva, algodão) e trucker (frente estruturada e tela atrás), em várias cores."),
  ("O boné é tamanho único?", "Sim, os dois modelos têm ajuste atrás."),
  ("Vocês atendem {local}?", "Sim, com envio para {local} ou retirada na fábrica em Guarulhos."),
  ("Em quanto tempo fica pronto?", "Até 5 dias úteis depois da arte aprovada."),
  ("Preciso mandar a logo em arquivo?", "Não precisa. Foto ou print já serve para a gente montar a prévia."),
  ("Tem nota fiscal?", "Sim, em todos os pedidos."),
  ("Quanto custa?", "Depende do modelo e da quantidade. Chama no WhatsApp que passamos o valor."),
 ],
}

GALERIA = {"roupa": ["p_C01","p_C02","p_C03","p_P01","p_P02"], "bone": ["p_B01","p_B02","p_B03","p_B04","p_B05"]}

# ---------------- lista de páginas (ordem = prioridade) ----------------
def paginas():
    L = []
    prio_prod = [p for p in PRODUTOS]
    gru = [x for x in LOCAIS if x[1] == "Guarulhos"]
    resto = [x for x in LOCAIS if x[1] != "Guarulhos"]
    # 1) produto x bairro de Guarulhos (e a cidade)
    for loc in gru:
        for p in prio_prod: L.append(("pl", p, None, loc))
    # 2) produto x segmento em Guarulhos
    for s in SEGMENTOS:
        for p in prio_prod: L.append(("ps", p, s, ("Guarulhos","Guarulhos","cidade")))
    # 3) produto x cidades vizinhas / SP
    for loc in resto:
        for p in prio_prod: L.append(("pl", p, None, loc))
    # 4) produto x segmento nas outras cidades
    for c in CIDADES[1:]:
        for s in SEGMENTOS:
            for p in prio_prod[:12] + prio_prod[17:]: L.append(("ps", p, s, (c, c, "cidade")))
    # 5) produto x segmento x bairros fortes de Guarulhos
    for b in BAIRROS_GRU[:30]:
        for s in SEGMENTOS[:10]:
            for p in [prio_prod[i] for i in (0,1,4,5,7,17,18)]:
                L.append(("ps", p, s, (b, "Guarulhos", "bairro")))
    seen, out = set(), []
    for t in L:
        u = url_de(t)
        if u not in seen: seen.add(u); out.append(t)
    return out

def url_de(t):
    k, p, s, loc = t
    ls = local_slug(*loc)
    if k == "pl": return "/%s-%s/" % (p[0], ls)
    return "/%s-para-%s-%s/" % (p[0], s[0], ls)

# ---------------- HTML ----------------
def page_html(t, todas, idx):
    k, p, s, loc = t
    nome, cidade, tipo = loc
    lt = local_txt(*loc)
    pslug, pnome, plural, foto, tec, grupo = p
    url = url_de(t)
    key = url
    ctx = dict(plural=plural, nomeC=pnome, local=lt, tec=pick(TEC[tec], key, "t"), cidade=cidade,
               plural_c=plural[0].upper()+plural[1:])
    if s:
        sslug, segp, para, benef = s
        ctx.update(para=para, segp=segp, beneficio=benef)
        h1a = "%s %s" % (pnome, para)
        h1b = "em %s" % lt
        title = "%s %s em %s | Krates" % (pnome, para.replace("para a ","para ").replace("para o ","para "), lt)
        desc = "%s %s em %s: %s. %s, prévia antes de produzir, até 5 dias úteis e nota fiscal. Orçamento no WhatsApp." % (
            pnome, para, lt, MIN[tec], "Bordado, DTF ou silk" if tec=="todas" else tec.upper() if tec!="bordado" else "Bordado de verdade")
    else:
        h1a = pnome
        h1b = "em %s" % lt
        title = "%s em %s | Krates bordado, DTF e silk" % (pnome, lt)
        desc = "%s em %s com a Krates: %s, prévia aprovada antes de produzir, até 5 dias úteis e nota fiscal. Peça pelo WhatsApp." % (pnome, lt, MIN[tec])
    if len(title) > 68: title = title.replace(" | Krates bordado, DTF e silk", " | Krates")
    abre = pick(ABRE, key, "a").format(**ctx)
    seg_p = pick(SEG_ABRE, key, "s").format(**ctx) if s else ""
    prova = pick(PROVA, key, "p"); prazo = pick(PRAZO, key, "z"); pag = pick(PAG, key, "g")
    ent = pick(ENTREGA["Guarulhos"] if cidade == "Guarulhos" else ENTREGA["_"], key, "e").format(cidade=cidade)
    faqs = pick(FAQ_POOL[grupo], key, "f", n=5)
    faqs = [(q.format(**ctx), a.format(**ctx)) for q, a in faqs]
    msg = "Olá, Krates! Vi a página de %s em %s e quero um orçamento." % (pnome.lower(), lt)
    galeria = [g for g in GALERIA[grupo] if g != foto][:4]
    # links internos: mesmo produto em outros locais, outros produtos no mesmo local
    rel_loc = [x for x in todas if x[1][0] == pslug and x[3] != loc and x[0] == "pl"]
    rel_loc = pick(rel_loc, key, "rl", n=8) if rel_loc else []
    rel_prod = [x for x in todas if x[3] == loc and x[1][0] != pslug and x[0] == "pl"]
    rel_prod = pick(rel_prod, key, "rp", n=8) if rel_prod else []
    rel_seg = [x for x in todas if x[0] == "ps" and x[3][1] == cidade and x[1][0] == pslug and x != t]
    rel_seg = pick(rel_seg, key, "rs", n=6) if rel_seg else []
    def lnk(x):
        kk, pp, ss, ll = x
        txt = pp[1] + (" " + ss[2] if ss else "") + " em " + local_txt(*ll)
        return '<a href="%s">%s</a>' % (url_de(x), esc(txt))
    tecs = {"bordado":"Bordado","dtf":"Estampa DTF","silk":"Silk screen","todas":"Bordado, DTF e silk"}[tec]
    ld = [{
        "@context":"https://schema.org","@type":"LocalBusiness","name":"Krates","url":SITE,
        "image":IM+foto+".webp","telephone":"+55 11 99589-9456","priceRange":"$$",
        "address":{"@type":"PostalAddress","addressLocality":"Guarulhos","addressRegion":"SP","addressCountry":"BR"},
        "areaServed":lt,"openingHours":"Mo-Fr 08:00-20:00",
        "makesOffer":{"@type":"Offer","itemOffered":{"@type":"Service","name":"%s em %s" % (pnome, lt)}}},
        {"@context":"https://schema.org","@type":"FAQPage","mainEntity":[
            {"@type":"Question","name":q,"acceptedAnswer":{"@type":"Answer","text":a}} for q,a in faqs]},
        {"@context":"https://schema.org","@type":"BreadcrumbList","itemListElement":[
            {"@type":"ListItem","position":1,"name":"Krates","item":SITE},
            {"@type":"ListItem","position":2,"name":cidade,"item":BASE+"/"+slug(cidade)+"/"},
            {"@type":"ListItem","position":3,"name":"%s em %s" % (pnome, lt),"item":BASE+url}]}]
    W = esc(wa(msg))
    gal = "".join('<figure class="g"><img loading="lazy" src="%s%s.webp" alt="%s %s"></figure>' % (IM, g, esc(pnome), esc(lt)) for g in galeria)
    faq_html = "".join("<details><summary>%s</summary><p>%s</p></details>" % (esc(q), esc(a)) for q, a in faqs)
    return f"""<!DOCTYPE html><html lang="pt-BR"><head><meta charset="utf-8"><meta name="viewport" content="width=device-width,initial-scale=1">
<title>{esc(title)}</title><meta name="description" content="{esc(desc)}"><link rel="canonical" href="{BASE}{url}">
<meta property="og:title" content="{esc(title)}"><meta property="og:description" content="{esc(desc)}"><meta property="og:image" content="{IM}{foto}.webp"><meta property="og:url" content="{BASE}{url}"><meta property="og:type" content="website">
<link rel="icon" href="https://rvcvendas26-del.github.io/despacho/marca/krates-icone-192.png"><link rel="preconnect" href="https://fonts.googleapis.com"><link rel="preconnect" href="https://fonts.gstatic.com" crossorigin>
<link href="https://fonts.googleapis.com/css2?family=Unbounded:wght@500;700&family=Archivo:wght@400;600;700;800&display=swap" rel="stylesheet"><link rel="stylesheet" href="/a.css">
<script type="application/ld+json">{json.dumps(ld, ensure_ascii=False)}</script></head><body>
<header class="top"><div class="bar glass"><a class="logo" href="{SITE}"><img src="/k_black.png" alt="Krates" width="28" height="30">KRATES</a><nav class="nav"><a href="{SITE}/#kx-cfg">Teste sua marca</a><a href="{SITE}/#kx-col">Coleção</a><a href="/{slug(cidade)}/">{esc(cidade)}</a></nav><a class="btn bwa" href="{W}"><i class="wa"></i>WhatsApp</a></div></header>
<main>
<section class="hero"><canvas class="lat" aria-hidden="true"></canvas><div class="w">
<div><span class="eyebrow">{esc(tecs)} · {esc(lt)}</span><h1 class="un">{esc(h1a)} <span class="gold">{esc(h1b)}</span></h1>
<p class="sub">{esc(abre)}</p>
<div class="bts"><a class="btn bwa" href="{W}"><i class="wa"></i>Pedir orçamento no WhatsApp</a><a class="btn bgl" href="{SITE}/#kx-cfg">Testar minha marca</a></div>
<ul class="fatos"><li>{esc(MIN[tec].capitalize())}</li><li>Pronto em até 5 dias úteis</li><li>Nota fiscal</li></ul></div>
<div class="card"><img src="{IM}{foto}.webp" alt="{esc(pnome)} em {esc(lt)} - Krates" width="500" height="625"><div class="lbl glass"><b>{esc(pnome)}</b><span>Krates · Guarulhos</span></div></div>
</div></section>
<div class="w"><div class="ctab"><div><h2>Orçamento em 2 minutos pelo WhatsApp.</h2><p>Você aprova a prévia antes de pagar · {esc(MIN[tec])}</p></div><a class="btn bwa" href="{W}"><i class="wa"></i>Pedir orçamento agora</a></div></div>
<section class="sec"><div class="w txt">
<h2 class="un">{esc(plural_cap(plural))} {'para ' + esc(s[1]) + ' ' if s else ''}em {esc(lt)}</h2>
{'<p>'+esc(seg_p)+'</p>' if s else ''}
<p>Na Krates, todas as camisetas, polos, moletons e bonés são personalizados {esc(TEC['todas'][h(key,'x')%3])}. {esc(prova)}</p>
<p>{esc(prazo)} {esc(ent)} {esc(pag)}</p>
<div class="gal">{gal}</div>
<div class="after"><a class="btn bwa" href="{W}"><i class="wa"></i>Quero {esc(plural)}</a></div>
</div></section>
<section class="sec dk"><div class="w"><h2 class="un">Como funciona</h2><ol class="steps">
<li><b>01</b><h3>Escolha a peça</h3><p>Diga qual peça, a cor e as quantidades.</p></li>
<li><b>02</b><h3>Mande a logo</h3><p>No WhatsApp. Foto ou print já serve.</p></li>
<li><b>03</b><h3>Aprove a prévia</h3><p>Você vê como fica, paga o sinal e a produção começa.</p></li>
<li><b>04</b><h3>Receba</h3><p>Em até 5 dias úteis, em {esc(lt)} ou em todo o Brasil.</p></li></ol>
<div class="after"><a class="btn bwa" href="{W}"><i class="wa"></i>Começar meu pedido</a></div></div></section>
<section class="sec"><div class="w"><h2 class="un">Perguntas sobre {esc(plural)} em {esc(lt)}</h2><div class="faq">{faq_html}</div>
<div class="after"><a class="btn bwa" href="{W}"><i class="wa"></i>Ainda com dúvida? Fala com a gente</a></div></div></section>
<section class="sec rel"><div class="w">
{('<h2>'+esc(pnome)+' em outras regiões</h2><div class="links">'+''.join(lnk(x) for x in rel_loc)+'</div>') if rel_loc else ''}
{('<h2>Outras peças em '+esc(lt)+'</h2><div class="links">'+''.join(lnk(x) for x in rel_prod)+'</div>') if rel_prod else ''}
{('<h2>'+esc(pnome)+' por segmento</h2><div class="links">'+''.join(lnk(x) for x in rel_seg)+'</div>') if rel_seg else ''}
</div></section>
</main>
<footer class="fim"><div class="w"><img src="/k_cream.png" alt="" width="60" height="64"><h2 class="un">Bora bordar <span class="gold">a sua marca?</span></h2><a class="btn bwa" href="{W}"><i class="wa"></i>Chamar no WhatsApp</a>
<p class="ct">WhatsApp (11) 99589-9456 · @kratesbr · Seg. a sex., 8h às 20h · Fábrica em Guarulhos/SP</p><p class="cnpj">KRATES · RVC VENDAS LTDA · CNPJ 66.927.529/0001-63 · <a href="{SITE}">krates.com.br</a></p></div></footer>
<a class="fixo btn bwa" href="{W}"><i class="wa"></i>Orçamento no WhatsApp</a>
<script src="/a.js" defer></script></body></html>"""

def plural_cap(s): return s[0].upper() + s[1:]

def hub_html(cidade, itens):
    links = "".join('<a href="%s">%s</a>' % (url_de(x), esc(x[1][1] + (" " + x[2][2] if x[2] else "") + " em " + local_txt(*x[3]))) for x in itens)
    W = esc(wa("Olá, Krates! Quero um orçamento em %s." % cidade))
    title = "Camisetas, polos e bonés personalizados em %s | Krates" % cidade
    return f"""<!DOCTYPE html><html lang="pt-BR"><head><meta charset="utf-8"><meta name="viewport" content="width=device-width,initial-scale=1"><title>{esc(title)}</title>
<meta name="description" content="Personalizados com bordado, DTF e silk em {esc(cidade)}: camisetas, polos, moletons e bonés com a sua logo. A partir de 3 peças, até 5 dias úteis e nota fiscal.">
<link rel="canonical" href="{BASE}/{slug(cidade)}/"><link rel="icon" href="https://rvcvendas26-del.github.io/despacho/marca/krates-icone-192.png"><link href="https://fonts.googleapis.com/css2?family=Unbounded:wght@500;700&family=Archivo:wght@400;600;700;800&display=swap" rel="stylesheet"><link rel="stylesheet" href="/a.css"></head><body>
<header class="top"><div class="bar glass"><a class="logo" href="{SITE}"><img src="/k_black.png" alt="Krates" width="28" height="30">KRATES</a><a class="btn bwa" href="{W}"><i class="wa"></i>WhatsApp</a></div></header>
<main><section class="sec" style="padding-top:130px"><div class="w"><span class="eyebrow">Bordado · DTF · Silk</span><h1 class="un">Personalizados em <span class="gold">{esc(cidade)}</span></h1>
<p class="sub">Camisetas, polos, moletons e bonés com a sua logo, feitos pela Krates em Guarulhos. Escolha abaixo.</p>
<div class="bts"><a class="btn bwa" href="{W}"><i class="wa"></i>Pedir orçamento</a></div></div></section>
<section class="sec rel"><div class="w"><div class="links">{links}</div></div></section></main>
<a class="fixo btn bwa" href="{W}"><i class="wa"></i>Orçamento no WhatsApp</a><script src="/a.js" defer></script></body></html>"""

def main():
    n = int(sys.argv[1]) if len(sys.argv) > 1 else 300
    todas = paginas()
    pub = todas[:n]
    hoje = datetime.date.today().isoformat()
    for i, t in enumerate(pub):
        d = os.path.join(OUT, url_de(t).strip("/"))
        os.makedirs(d, exist_ok=True)
        with open(os.path.join(d, "index.html"), "w") as f: f.write(page_html(t, pub, i))
    # hubs por cidade
    porcid = {}
    for t in pub: porcid.setdefault(t[3][1], []).append(t)
    for c, its in porcid.items():
        d = os.path.join(OUT, slug(c)); os.makedirs(d, exist_ok=True)
        with open(os.path.join(d, "index.html"), "w") as f: f.write(hub_html(c, its))
    # sitemaps (até 5000 por arquivo)
    urls = ["/"] + ["/%s/" % slug(c) for c in porcid] + [url_de(t) for t in pub]
    parts = [urls[i:i+5000] for i in range(0, len(urls), 5000)]
    for j, part in enumerate(parts):
        with open(os.path.join(OUT, "sitemap-%d.xml" % (j+1)), "w") as f:
            f.write('<?xml version="1.0" encoding="UTF-8"?>\n<urlset xmlns="http://www.sitemaps.org/schemas/sitemap/0.9">\n')
            for u in part: f.write("<url><loc>%s%s</loc><lastmod>%s</lastmod></url>\n" % (BASE, u, hoje))
            f.write("</urlset>\n")
    with open(os.path.join(OUT, "sitemap.xml"), "w") as f:
        f.write('<?xml version="1.0" encoding="UTF-8"?>\n<sitemapindex xmlns="http://www.sitemaps.org/schemas/sitemap/0.9">\n')
        for j in range(len(parts)): f.write("<sitemap><loc>%s/sitemap-%d.xml</loc><lastmod>%s</lastmod></sitemap>\n" % (BASE, j+1, hoje))
        f.write("</sitemapindex>\n")
    with open(os.path.join(OUT, "robots.txt"), "w") as f:
        f.write("User-agent: *\nAllow: /\nSitemap: %s/sitemap.xml\n" % BASE)
    with open(os.path.join(OUT, "index.html"), "w") as f: f.write(hub_html("Guarulhos e região", pub[:600]).replace(BASE+"/guarulhos-e-regiao/", BASE+"/"))
    with open(os.path.join(OUT, "CNAME"), "w") as f: f.write("sp.krates.com.br\n")
    print("total possível:", len(todas), "| publicadas:", len(pub))

if __name__ == "__main__":
    main()
