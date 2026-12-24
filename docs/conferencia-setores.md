# Revisão do campus por setor

A base de comparação é a versão `38f6c8d`, com 69 volumes e 35,42 ha. A nova implantação cobre 38,35 ha e tem 78 volumes. Os seis novos volumes do lado leste ficam integralmente fora do polígono anterior. A diferença de área é de 2,93 ha. O perímetro de estudo não indica os limites de propriedade da UCS.

## O que veio de cada fonte

- **Mapa e capturas originais**. O primeiro desenho usou as vias e projeções dos prédios dos recortes do usuário. Três marcadores do Google Maps deram a referência espacial. O recorte já abrangia o HG e o prolongamento até o Bloco S quando passou pela etapa de detalhamento.
- **Esri World Imagery**. A leitura visual no zoom 19 orientou as correções nas alas e ligação triangular do HG, no CETEC e nos blocos B e S. Também orientou os detalhes da praça central, chafariz, degraus, tendas, biblioteca, Convivência, passarelas, pista, margens dos lagos, píeres, áreas arborizadas e vagas. Os geradores construíram as formas esquemáticas. Não há um cadastro de elementos baixado da Esri nem uma fotografia aplicada ao terreno.
- **Primeira [revisão com o Google Maps](revisao-maps.md)**. Adicionou três massas de cobertura, UCS_67 a UCS_69, ajustou o Bloco V, passarelas, telhados, marcações e rotatória. Manteve o recorte que terminava na Graziotin. Isso explica a omissão da área de Grandes Animais.
- **Nova revisão**. A leitura do modo Mapa orientou os nomes, projeções sob as árvores e ligações. A camada Satélite orientou o desenho de coberturas, pátios, vegetação e pisos. A captura adicional do usuário delimita o retorno a leste. Os elementos anteriores que se mostraram compatíveis foram mantidos.
- **FABDEM V1-2**. A elevação vem da mesma janela do modelo de terreno em todas as versões. Foram mantidas as 417 amostras do perímetro anterior e incluídas outras 38. Não há exagero vertical. No leste, o ponto mais baixo da malha fica próximo de 778 m. A base de apresentação foi rebaixada para 770 m.

## Comparação visual

Os pares indicam centros aproximados das vistas consultadas no Google Maps, em latitude e longitude WGS 84. São referências para repetir a inspeção. Os códigos UCS_nn são identificadores internos e não números oficiais de bloco.

| Referência | O que foi conferido e alterado |
|---|---|
| −29.161826, −51.145934 | Clínica de Grandes Animais e Instituto Hospitalar Veterinário. Incluídos UCS_72 e UCS_73, o anexo UCS_74, a cobertura UCS_75, ramal em L, pátio, vagas e travessia. A ficha do Instituto identifica o Setor de Grandes Animais como Bloco 47/56. A separação de cada função entre as alas segue a posição aproximada dos dois marcadores. |
| −29.160415, −51.146749 | Pavilhões leste UCS_70 e UCS_71, com cumeeiras paralelas à rua, acesso e mata. As funções não foram confirmadas. A Rua 44 05 27 entra pelo norte. Onde ela continua para fora do recorte, o caminho mais estreito sob as copas retorna à Graziotin. |
| −29.161394, −51.146995 | Praça do Lago e Nexus Vet separados. Revistas as coberturas cerâmicas, quadras de cores distintas, balizas, caminhos e aproximação do Bloco 46. Mantidos os dois lagos, a pista e o píer maior. |
| −29.160669, −51.149837 | Academia, Blocos 70, 58, 71, J e pavilhão. Mantida a cobertura visível em satélite na área clara do mapa junto ao 70. Corrigida a duplicação da quadra de areia. |
| −29.160849, −51.152381 | Blocos H, E, F e UCS Cinema. Identificados E e Cinema pelo mapa. Novos telhados e ligações cobertas, além de vagas e canteiros. |
| −29.162255, −51.152549 | Praça central, Biblioteca, Convivência e Teatro. Ajustados o contorno do teatro e detalhes dos telhados. Preservados os elementos radiais, tendas e degraus. |
| −29.162329, −51.150335 | Píer no lago menor, estacionamento e canteiros, dois volumes auxiliares UCS_76 e UCS_77. Corrigidas as referências de Decake, restaurante e TecnoUCS. A função do edifício quadrangular próximo ao marcador TecnoUCS permanece incerta. |
| −29.163512, −51.147880 | Separados os rótulos dos blocos D e V e das alas adjacentes. Conferidos do zoológico ao Bloco 46, acessos, áreas pavimentadas, estacionamento e ligação entre o CETEC e o B. |
| −29.165266, −51.148060 | Mantidos os contornos da Reitoria e do S. Detalhados os telhados do S e do Anatômico e os caminhos junto ao Galpão Crioulo. A capela permanece um ponto sob a mata, sem projeção confiável. |
| −29.161694, −51.155384 | HG, Centro Clínico e EETCS. Inclusão da cobertura UCS_78 ao sul da ala leste do HG, ajustes de telhados, estacionamento, acessos e travessias. |

O estudo mantém os demais limites pedidos. O Ginásio Poliesportivo III além da rotatória norte e os blocos 39 e 57 além do caminho leste aparecem nas vistas mais abertas, fora do recorte utilizado.

## Limites da verificação

O Google Maps exibiu créditos de Airbus, CNES / Airbus e Maxar Technologies. O ano ©2026 não identifica o dia do voo ou da passagem do satélite. As imagens não permitem concluir que toda divergência decorra de uma obra recente. Copas, deslocamento aparente dos telhados, sombras e diferenças de escala introduzem incerteza de vários metros. A leitura foi visual por setor, sem confirmação de cada estrutura menor em campo. Alturas, pisos, inclinações, cercas, marcações, passagens e distribuição das árvores são ilustrativos. Nenhuma imagem de satélite está incorporada ao modelo.

As verificações em `src/check.py` comparam os dados anteriores, as interseções dos volumes, a validade do GeoJSON, a cota da base, a malha e o HTML. A atribuição e as limitações do relevo estão no [LEIA-ME](../src/LEIA-ME.txt).
