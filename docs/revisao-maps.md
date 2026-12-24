# Conferência visual da UCS no Google Maps

A vista de satélite do Maps carregou nesta revisão. As referências anteriores foram as três capturas de mapa, os marcadores da UCS, do Bloco 71 e do UCS Teatro e, para os detalhes, a Esri World Imagery. A consulta ao Maps permitiu comparar a cobertura das edificações com a versão `f5cf5e4`. Os créditos exibidos na vista geral citam Airbus, CNES / Airbus e Maxar Technologies. O ano de copyright não determina a data de aquisição.

## Onde conferir

As coordenadas WGS 84 abaixo indicam o centro de cada vista, em latitude e longitude. Não representam pontos levantados em campo.

| Centro aproximado da vista | Referência usada | Alteração na representação |
|---|---|---|
| −29.160200, −51.148848 | Bloco 70 e academia | Pavilhão UCS_67 no lugar de uma superfície esportiva descoberta, pátio, cobertura em duas águas e faixas na academia |
| −29.162255, −51.152549 | Cinema e Central de Atendimento | Volume UCS_68 com frente curva, ligações cobertas e elemento radial na rotatória |
| −29.162623, −51.149921 | Restaurante e estacionamento sul | Edifício UCS_69 com recuo quadrangular na cobertura, ajuste das vagas, contornos do restaurante e do Bloco V |
| −29.161665, −51.156746 | Hospital Geral | Detalhes elevados do volume principal e marcações de estacionamento |
| −29.165771, −51.148120 | Reitoria e Bloco S | Coberturas inclinadas do Bloco A, mantendo a implantação anterior |

## Como interpretar as diferenças

Os três volumes adicionais estavam ausentes na maquete. A comparação não permite datar sua construção. As formas foram ajustadas visualmente no sistema local do campus. As alturas de 11, 7 e 12 m são valores de representação, na ordem dos identificadores acima. A função das construções, a tecnologia das faixas escuras e os usos internos não foram confirmados.

O perímetro e as 417 amostras de terreno foram mantidos. Os identificadores de 1 a 66 foram preservados. O esqueleto e o DXF descrevem volumes principais. No modo Maquete, elementos adicionais mostram o perfil das coberturas. O modelo não contém imagens do Maps.

## Manutenção

- [Ajustes de implantação](../src/revisao_maps.py) e [detalhes em três dimensões](../src/detalhes.py).
- [Verificações de integridade](../src/check.py) e [testes do visualizador](../src/test.py).
- [Referenciais, fontes e limites de precisão](../src/LEIA-ME.txt).
