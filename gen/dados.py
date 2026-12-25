# Dados das páginas de busca da Krates (sp.krates.com.br)
# Só fatos confirmados: bordado a partir de 3 peças, DTF/silk a partir de 5, até 5 dias úteis após a arte aprovada,
# nota fiscal, prévia antes de produzir, sinal + restante na retirada/envio, Pix ou link, envio para todo o Brasil,
# atendimento seg. a sex. 8h às 20h pelo WhatsApp (11) 99589-9456. Nada de preço.

GRU = "Guarulhos"
LOCAIS = []  # (nome, cidade, tipo)  tipo: bairro|cidade|zona

BAIRROS_GRU = ["Centro","Vila Augusta","Macedo","Gopoúva","Vila Galvão","Jardim Maia","Picanço","Vila Rosália","Bom Clima",
 "Jardim Santa Mena","Taboão","Cocaia","Cumbica","Bonsucesso","Pimentas","Jardim Presidente Dutra","São João","Vila Fátima",
 "Cabuçu","Água Chata","Lavras","Jardim Adriana","Ponte Grande","Vila Barros","Parque Cecap","Jardim Tranquilidade","Vila Endres",
 "Torres Tibagy","Vila Rio de Janeiro","Itapegica","Jardim Bela Vista","Cidade Seródio","Jardim Angélica","Vila Any",
 "Parque Continental","Jardim Santa Francisca","Jardim São Paulo","Jardim Cumbica","Parque Jurema","Vila Nova Bonsucesso",
 "Jardim Álamo","Ponte Alta","Jardim Novo Portugal","Inocoop","Parque Uirapuru","Jardim Fortaleza","Haroldo Veloso",
 "Jardim Paraíso","Jardim Arapongas","Vila Flórida","Vila Leonor","Jardim Pinhal","Recreio São Jorge","Jardim Guilhermino",
 "Jardim Belvedere","Parque Primavera","Vila Camargos","Jardim Rosa de França","Vila Galvão Velha","Parque Santo Antônio",
 "Jardim Silvestre","Jardim Nova Cumbica","Jardim Acácio","Vila Carmela","Jardim Odete","Parque Alvorada","Jardim Ponte Alta",
 "Jardim Capri","Jardim Normandia","Jardim Aeródromo","Vila Paraíso","Parque Industrial Cumbica"]
CIDADES = ["Guarulhos","Arujá","Itaquaquecetuba","Mairiporã","Santa Isabel","Mogi das Cruzes","Suzano","Poá",
 "Ferraz de Vasconcelos","Caieiras","Franco da Rocha","São Paulo"]
ZONAS_SP = ["Penha","Tatuapé","Vila Maria","Santana","Tucuruvi","Jaçanã","Tremembé","Vila Guilherme","Mooca","Itaquera",
 "São Miguel Paulista","Ermelino Matarazzo","Ponte Rasa","Cangaíba","Vila Matilde","Carrão","Aricanduva","Guaianases",
 "Itaim Paulista","Vila Medeiros","Casa Verde","Freguesia do Ó","Parque Novo Mundo","Belém","Vila Formosa","Água Rasa",
 "Vila Prudente","Artur Alvim","Cidade Líder","José Bonifácio","Lajeado","Vila Curuçá","Jardim Helena","Vila Jacuí",
 "Cachoeirinha","Mandaqui","Limão","Vila Sabrina","Jardim Brasil","Vila Nivi"]
BAIRROS_OUTRAS = {
 "Arujá":["Centro","Jardim Fazenda Rincão","Jordanópolis","Barreto","Parque Rodrigo Barreto","Arujá Country Club"],
 "Itaquaquecetuba":["Centro","Vila Virgínia","Jardim Moraes","Monte Belo","Jardim Caiubi","Vila Zeferina","Jardim Odete","Pequeno Coração"],
 "Mogi das Cruzes":["Centro","Braz Cubas","Jundiapeba","César de Souza","Mogi Moderno","Vila Oliveira"],
 "Suzano":["Centro","Jardim Revista","Palmeiras","Vila Amorim","Boa Vista"],
 "Poá":["Centro","Calmon Viana","Jardim Nova Poá"],
 "Ferraz de Vasconcelos":["Centro","Vila Santa Margarida","Jardim São João"],
}
for b in BAIRROS_GRU: LOCAIS.append((b, GRU, "bairro"))
for c in CIDADES: LOCAIS.append((c, c, "cidade"))
for z in ZONAS_SP: LOCAIS.append((z, "São Paulo", "zona"))
for c, bs in BAIRROS_OUTRAS.items():
    for b in bs: LOCAIS.append((b, c, "bairro"))

# produtos: slug, nome (para título), plural/curto, foto, técnica principal, grupo
PRODUTOS = [
 ("camiseta-personalizada","Camiseta personalizada","camisetas personalizadas","p_C01","todas","roupa"),
 ("camiseta-bordada","Camiseta bordada","camisetas bordadas","p_C01","bordado","roupa"),
 ("camiseta-com-logo","Camiseta com logo","camisetas com a sua logo","p_C02","todas","roupa"),
 ("camiseta-para-empresa","Camiseta para empresa","camisetas para empresa","p_C01","todas","roupa"),
 ("uniforme-personalizado","Uniforme personalizado","uniformes personalizados","p_P01","todas","roupa"),
 ("uniforme-bordado","Uniforme bordado","uniformes bordados","p_P01","bordado","roupa"),
 ("uniforme-para-empresa","Uniforme para empresa","uniformes para empresa","p_P01","todas","roupa"),
 ("camisa-polo-bordada","Camisa polo bordada","camisas polo bordadas","p_P01","bordado","roupa"),
 ("camisa-polo-personalizada","Camisa polo personalizada","camisas polo personalizadas","p_P02","todas","roupa"),
 ("polo-baby-look-personalizada","Polo baby look personalizada","polos baby look","p_P02","bordado","roupa"),
 ("camiseta-manga-longa-personalizada","Camiseta manga longa personalizada","camisetas manga longa","p_C03","todas","roupa"),
 ("camiseta-oversized-personalizada","Camiseta oversized personalizada","camisetas oversized","p_C02","bordado","roupa"),
 ("moletom-personalizado","Moletom personalizado","moletons personalizados","p_C03","bordado","roupa"),
 ("camiseta-dtf","Camiseta estampada em DTF","camisetas em DTF","p_C02","dtf","roupa"),
 ("camiseta-silk-screen","Camiseta em silk screen","camisetas em silk","p_C01","silk","roupa"),
 ("estamparia-de-camisetas","Estamparia de camisetas","camisetas estampadas","p_C02","dtf","roupa"),
 ("bordado-em-camiseta","Bordado em camiseta","camisetas bordadas","p_C01","bordado","roupa"),
 ("bone-personalizado","Boné personalizado","bonés personalizados","p_B01","bordado","bone"),
 ("bone-bordado","Boné bordado","bonés bordados","p_B03","bordado","bone"),
 ("bone-com-logo","Boné com logo","bonés com a sua logo","p_B02","bordado","bone"),
 ("bone-trucker-personalizado","Boné trucker personalizado","bonés trucker","p_B04","bordado","bone"),
 ("bone-com-iniciais","Boné com iniciais bordadas","bonés com iniciais","p_B03","bordado","bone"),
]

# segmentos (para quem)
SEGMENTOS = [
 ("empresa","empresas","para a equipe da sua empresa","a equipe passa a ser reconhecida pelo cliente na hora"),
 ("evento","eventos","para o seu evento","todo mundo do evento sai identificado e a foto fica bonita"),
 ("igreja","igrejas","para a igreja e os ministérios","ministério de louvor, recepção e equipes ficam padronizados"),
 ("academia","academias","para a academia e os professores","professores e alunos vestem a marca da academia"),
 ("barbearia","barbearias","para a barbearia","barbeiros com a logo no peito passam mais confiança"),
 ("restaurante","restaurantes","para o restaurante","salão e cozinha ficam com a cara da casa"),
 ("lanchonete","lanchonetes","para a lanchonete","atendimento uniformizado vende mais"),
 ("transportadora","transportadoras","para motoristas e ajudantes","quem chega na entrega já mostra de qual empresa é"),
 ("salao-de-beleza","salões de beleza","para o salão de beleza","a equipe do salão fica alinhada com a marca"),
 ("clinica","clínicas","para a clínica e a recepção","recepção e equipe passam mais profissionalismo"),
 ("escola","escolas","para professores e eventos da escola","equipe e eventos da escola ficam identificados"),
 ("loja","lojas","para os vendedores da loja","o cliente acha o vendedor na hora"),
 ("oficina-mecanica","oficinas mecânicas","para a oficina mecânica","a oficina passa imagem de empresa organizada"),
 ("pet-shop","pet shops","para o pet shop","banho e tosa com a logo no peito"),
 ("condominio","condomínios","para portaria e zeladoria do condomínio","portaria e manutenção identificadas"),
 ("delivery","entregadores","para entregadores e delivery","o cliente reconhece quem está entregando"),
 ("formatura","formaturas","para a turma de formatura","a turma ganha uma peça de lembrança"),
 ("familia","festas de família","para a festa da família","a família inteira na mesma camiseta"),
 ("equipe-de-vendas","equipes de vendas","para a equipe de vendas","vendedor uniformizado passa credibilidade"),
 ("construtora","construtoras","para a equipe da obra","a equipe da obra fica identificada"),
]
