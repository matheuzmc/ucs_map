"""Revisão visual sobre o sistema local já usado em campus.py.

Os contornos de cobertura aproximam a projeção no chão. A vista de cima
não determina a altura ou o uso dos volumes. Preservar IDs 1 a 66.
"""
from shapely.geometry import box
from shapely.affinity import rotate

def revisar(blocks, add, replace, poly, strip, merge, walks, paths, secondary,
            parking, sports, mark, wood, paint, boundary, water, roads):
    # Ao lado do 70, a área antes representada em verde tem cobertura contínua.
    sports=sports.difference(box(965,85,1120,288))
    add('Pavilhão junto ao Bloco 70',11,
        '988 135 1070 93 1117 185 1112 188 1117 199 1042 237 1036 226 1033 228')
    # Volume de frente curva entre o cinema e a Central de Atendimento.
    add('Pavilhão junto ao UCS Cinema',7,
        '436 427 519 406 532 407 547 412 543 422 536 432 525 440 511 447 444 466')
    # Prédio a oeste do TecnoUCS. A reentrância da cobertura é modelada à parte.
    add('Edifício junto ao estacionamento sul',12,
        '665 847 705 846 705 841 728 841 728 864 724 864 724 910 665 910')
    replace(16,poly('625 752 642 730 665 745 681 723 697 727 710 737 717 749 706 766 729 781 712 804 684 786 677 798 652 784 658 773'))
    # Pátio e duas seções do telhado adjacentes à ala do Bloco V.
    replace(19,poly('832 799 870 778 898 827 902 825 876 776 911 760 942 817 933 821 939 832 859 873'))
    # Passagens e travessias interpretadas da imagem, sem inferência de acessibilidade.
    walks.extend([strip(line,w) for line,w in [
        ('509 437 515 458 509 489 508 520 526 522',9),
        ('431 485 456 482 461 454',11),
        ('615 352 633 345 646 342',15),
        ('507 345 509 323 485 286 470 268 448 246',8),
        ('709 792 739 810 752 817',14),
        ('1065 210 1108 187 1137 173',6),
        ('-462 355 -458 342 -440 336',7)]])
    footprints=merge([g for _,_,g in blocks])
    walks=[g.difference(footprints).intersection(boundary) for g in walks]
    # Quadra clara a nordeste da pista e faixas junto à academia.
    sand=poly('1246 219 1274 193 1317 249 1287 275')
    sports=merge([sports,sand])
    mark=merge([mark,sand.buffer(-4,join_style=2).boundary.buffer(.62),strip('1270 247 1293 225',1)])
    paving=merge([poly('989 260 1040 236 1119 198 1152 252 1180 271 1150 299 1088 280 1024 298'),
                  poly('868 168 993 108 1006 124 968 158 910 195'),
                  poly('660 836 683 812 727 822 754 868 742 918 661 917'),
                  poly('437 414 523 403 507 445 460 487 417 450')])
    # Manter as vagas a oeste da nova edificação e liberar o caminho ao sul.
    parking=merge([parking,poly('565 818 637 799 660 825 655 923 551 920'),
                   poly('840 301 867 292 917 316 882 333'),
                   box(-548,484,-302,520)])
    secondary=secondary.difference(box(643,846,730,900))
    secondary=merge([secondary,strip('646 915 655 856 679 815 728 828 751 869 742 908 713 932',6,True),
                     strip('896 176 934 155 989 127',7),strip('1098 95 1111 138 1124 167 1111 200',6)])
    paths=merge([paths,*walks,*[strip(s,w) for s,w in [
        ('710 881 738 869 759 873 791 900',5),
        ('666 858 643 833 598 835 554 865',5),
        ('560 789 540 821 519 841 489 884',5),
        ('620 392 630 417 653 444 681 452',4),
        ('1130 200 1124 239 1151 259 1197 286',5),
        ('-516 439 -514 490 -486 510',4),
        ('-349 461 -341 486 -312 510',5)]]])
    wet=merge(water)
    parking=parking.difference(footprints.buffer(5)).difference(paving).difference(wet)
    secondary=secondary.difference(footprints.buffer(.6)).difference(wet)
    paths=paths.difference(footprints).difference(wet)
    paving=paving.difference(merge([sports,footprints,roads,wet])).intersection(boundary)
    # Conjunto de vagas a oeste do Bloco 70 e em frente ao hospital.
    bays=[]
    for x,y,n,angle in [(844,200,15,-25),(868,197,17,-25),(890,185,15,-25),(-529,495,43,-90),(-524,516,41,-90)]:
        bays.extend(rotate(box(x-5,y+i*5.3,x+5,y+i*5.3+.48),angle,origin=(x,y)) for i in range(n))
    paint=merge([paint,*bays]).intersection(parking).difference(secondary.buffer(1))
    wood=wood.difference(merge([footprints,paving,paths,secondary,parking,sports]).buffer(4)).buffer(-2).buffer(2).simplify(1)
    return walks,paths,secondary,parking,sports,mark,wood,paint,paving
