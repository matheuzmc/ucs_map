from shapely import Polygon, LineString, Point, box, unary_union, affinity, orient_polygons
from scipy.interpolate import splprep,splev
import numpy as np
def coords(s):return np.fromstring(s,sep=' ').reshape(-1,2)
def poly(s):return Polygon(coords(s)).buffer(0)
def smooth(s,closed=False):
 p=coords(s)
 if closed:p=np.vstack((p,p[0]))
 tck,u=splprep(p.T,s=0,per=closed,k=min(3,len(p)-1))
 return LineString(np.array(splev(np.linspace(0,1,int(LineString(p).length/5)+1),tck)).T).simplify(.45)
def ring(x,y,r,w):
 return Point(x,y).buffer(r+w/2).difference(Point(x,y).buffer(r-w/2))
def strip(s,w,curve=False):
 return (smooth(s) if curve else LineString(coords(s))).buffer(w/2,quad_segs=4)
def oval(x,y,a,b):
 return affinity.scale(Point(x,y).buffer(1),a,b)
def merge(seq):return unary_union(seq).buffer(0)
north='67 509 66 450 71 400 69 323 79 254 110 210 165 179 240 178 335 182 446 197 530 203 585 199 665 183 810 157 927 132 994 104 1081 52'
east='1081 52 1142 69 1177 82 1210 109 1255 177 1320 271 1368 348 1407 402 1425 451 1427 490 1418 537 1375 658 1407 706 1427 767 1425 821 1395 887 1360 938 1331 957 1289 964 1210 960 1148 983'
south='67 509 110 541 161 647 203 712 213 786 214 849 230 901 268 944 321 962 350 964 461 944 568 942 719 942 759 946 792 966 813 993 816 1030 810 1088'
se='1148 983 1085 1019 1100 1086'
circles=[(67,509,47,12),(1081,52,26,9),(1148,983,21,9)]
boundary=merge([Polygon([*smooth(north).coords,*list(smooth(east).coords)[1:],*list(smooth(se).coords)[1:],*list(smooth(south).coords)[::-1]]).buffer(13),*[Point(x,y).buffer(r+w/2+3) for x,y,r,w in circles]])
boundary=boundary.intersection(box(0,0,1642,1072)).simplify(.65)
roads=merge([strip(north,18,1),strip(east,10,1),strip(south,19,1),strip("1148 983 1085 1019",9),*[ring(*c) for c in circles]]).difference(merge([Point(x,y).buffer(r-w/2) for x,y,r,w in circles]))
secondary=merge([strip(s,w,cur) for w,cur,s in [
(8,0,'775 165 821 242 859 300 903 346 922 380'),
(8,0,'758 169 782 223 813 275 826 315 830 434 882 593 957 788 988 863 1040 959 1085 1019'),
(8,0,'826 315 860 300'),(7,0,'852 172 926 301'),(7,1,'855 191 882 192 910 230 943 289 940 302 925 302'),
(8,1,'618 348 660 388 716 406 784 415 828 434 835 453'),
(7,0,'465 195 465 224 523 303 523 329 513 345 618 346'),
(5,1,'464 224 446 263 443 309 461 342 515 344'),
(7,0,'673 454 674 638 681 647 746 647'),(7,0,'835 454 679 452 673 454'),
(7,0,'709 453 709 646'),(7,0,'743 453 747 647 747 698 741 739 751 779 766 819 774 902 785 929 804 969'),
(7,0,'786 454 790 682 781 694 746 711'),(7,1,'833 455 836 523 836 618 830 680 820 727'),
(6,1,'111 539 169 538 217 540 222 571 227 681 230 741 252 749 297 747'),
(7,0,'203 711 229 693 247 686 297 670'),(7,0,'228 719 395 703'),
(6,1,'246 685 245 650 259 634 290 633'),
(5,0,'270 338 281 381 299 439 318 458 342 472 374 548 413 585 457 644 592 753 602 769 603 794'),
(7,1,'465 945 496 878 540 831 601 796 654 811 775 900'),
(7,0,'488 896 748 888'),(6,0,'505 866 715 862'),(6,0,'544 830 673 826'),
(7,0,'961 801 1016 803 1075 797 1123 769 1178 707 1207 660 1228 653 1310 653 1376 658'),
(7,0,'1193 653 1204 356 1172 319 1133 300 1088 296 1045 307'),
(5,0,'892 328 972 330 980 339 1006 339'),(6,0,'1013 1080 1021 1004 1036 950'),
(6,0,'1154 973 1216 901 1260 850 1322 749 1375 658'),
(5,0,'1424 454 1346 456 1303 376 1283 304 1317 278'),
(7,0,'412 193 420 293 438 407'),(6,0,'369 330 436 283 446 284'),(7,0,'382 290 445 268'),(6,0,'384 254 455 237'),(7,0,'388 390 487 370'),(7,0,'402 421 510 388'),(6,0,'370 358 447 324'),(7,0,'391 371 456 341')]])
paths=merge([strip(s,4) for s in ['270 359 314 447 342 471 378 480','377 547 415 480 462 453 525 465','463 454 453 413 521 397','499 379 470 419 440 421 390 430','435 405 420 355 361 366','512 463 512 395 566 379','586 344 592 316 628 287 657 318','627 347 637 364 650 392 688 410 774 422 823 439','883 431 922 474 924 532','1006 339 1047 306','964 820 898 836 843 799 780 793 748 730','1191 598 1216 591 1244 605','206 695 328 665 369 627','108 541 206 551 282 588 320 608','713 805 721 778 760 750','745 647 762 682 774 723 794 776']])
parking=merge([poly(s) for s in ['663 438 826 434 854 522 852 646 836 755 817 782 804 721 772 706 764 798 736 806 717 730 732 701 723 669 662 663','471 926 487 885 519 839 601 790 647 800 747 869 788 925','207 544 234 546 239 620 309 617 313 687 467 675 504 703 410 733 227 764','354 302 382 260 386 217 444 203 501 297 495 375 402 431 379 370','835 187 875 177 951 289 958 310 918 317']])
water=[Polygon(smooth(s,True).coords).buffer(0) for s in [
'483 806 483 778 491 750 517 740 534 760 560 760 567 777 550 798 514 816',
'1220 555 1221 505 1231 463 1258 454 1288 450 1320 464 1349 494 1371 522 1385 557 1369 595 1368 617 1355 624 1341 635 1284 636 1264 628 1261 603 1247 574',
'1179 750 1199 700 1229 707 1235 722 1254 719 1249 696 1225 700 1201 694 1219 664 1259 659 1339 661 1336 686 1306 724 1284 754 1241 773 1203 768']]
pitch=box(1005,393,1177,656)
track=LineString([(1091,393),(1091,656)]).buffer(104).difference(LineString([(1091,393),(1091,656)]).buffer(91))
sports=merge([pitch,poly('1245 249 1276 228 1310 278 1280 298'),box(1243,299,1280,372),poly('972 176 1060 133 1114 239 1025 284')])
mark=merge([pitch.boundary.buffer(.55),strip('1005 524 1177 524',1.1),ring(1091,524,19,1.1),*[box(1049,y,1133,y+34).boundary.buffer(.55) for y in (393,622)],*[box(1071,y,1111,y+11).boundary.buffer(.55) for y in (393,645)]])
# Ground footprints, approximate roof rise in metres
blocks=[]
def add(name,h,s):
 g=poly(s) if isinstance(s,str) else s
 g=g.intersection(boundary)
 assert g.geom_type=='Polygon' and g.area>10,name
 blocks.append((name,h,g))
add('Bloco H',12,'119 239 162 244 152 350 109 346')
add('Bloco • ala norte',10,'205 217 249 210 262 285 218 293')
add('Bloco • ala sul',13,'217 298 259 290 282 425 239 433')
add('Bloco F',14,'311 299 356 288 367 325 360 327 363 336 367 334 394 438 351 450 323 344 330 342 328 333 320 335')
add('Anexo do Bloco F',4,'300 456 308 467 312 495 301 495')
add('Bloco • ala central',11,'512 225 528 226 528 230 570 233 570 227 597 229 590 338 550 336 554 258 545 257 544 277 510 275')
add('Anexo central',4,'536 302 549 301 548 316 536 316')
add('UCS Cinema',9,'505 350 614 352 613 398 592 398 592 402 569 402 569 398 505 398')
add('Bloco J',13,'643 231 669 217 701 276 748 251 769 293 724 317 756 378 731 392 701 337 655 362 628 312 674 287')
add('Anexo do Bloco J',4,'774 359 789 355 795 377 780 381')
add('Central de Atendimento',6,'370 476 396 442 437 428 445 457 457 454 467 480 441 481 438 499 443 512 421 520 386 519 377 499')
add('Biblioteca Central • UCSTec',15,'533 439 624 439 624 519 610 519 610 553 621 553 621 605 577 605 577 588 533 588 533 557 517 557 517 509 533 509')
add('Anexo oeste',4,'246 594 275 589 275 611 240 611 240 600')
add('Centro de Convivência',8,'309 605 325 579 344 590 358 572 367 583 378 568 406 582 419 610 445 642 465 669 354 684 327 669')
add('UCS Teatro',15,'244 759 295 752 296 759 323 755 324 759 340 756 348 804 302 813 309 890 261 899 251 835 259 834')
add('Restaurante Universitário',7,'626 755 645 730 669 747 685 725 703 727 717 748 701 770 725 788 706 812 682 794 676 803 650 787 650 778')
add('Anexo do restaurante',4,'771 786 800 770 811 798 784 813')
add('TecnoUCS',13,'788 846 827 827 885 949 841 968')
add('Bloco V',11,'824 794 866 772 899 838 906 834 880 788 923 767 957 833 864 878')
add('Bloco D',14,'882 880 906 868 903 860 939 842 943 847 966 835 1018 950 993 962 985 946 976 951 982 963 933 986 923 969 904 978 899 966 921 955')
add('Bloco C',12,'835 1017 984 1003 986 1031 956 1034 957 1047 860 1053 859 1042 838 1044')
add('CETEC • trecho visível',10,'885 1055 966 1049 966 1036 999 1034 1000 1080 855 1080 855 1057 884 1057')
add('Bloco 70',10,'919 190 954 172 1012 285 1009 287 1019 303 978 325 970 308 966 309 939 255 943 253 925 217 930 214')
add('Bloco 58',12,'841 343 883 327 906 375 902 377 933 463 892 480 872 429 876 427 863 392 859 394')
add('Bloco 71 • UCSGRAPHENE',15,'923 498 967 498 968 556 960 556 960 579 968 579 970 641 924 642 924 587 937 587 937 556 924 556')
add('Academia • complexo esportivo',10,'1123 100 1153 108 1157 103 1182 113 1180 117 1203 126 1188 183 1250 205 1230 268 1125 233 1145 172 1104 159')
add('Anexo esportivo',4,'1168 272 1172 259 1189 263 1185 277')
add('Praça do Lago',5,'1218 600 1246 586 1260 604 1261 623 1252 623 1254 644 1247 644 1247 648 1228 648 1228 645 1218 645')
add('Bloco 46 • Veterinária',9,'1343 772 1393 793 1388 803 1393 805 1388 817 1380 813 1357 857 1311 837')
add('Veterinária • ala sul',9,'1309 850 1357 863 1336 937 1288 925')
add('Veterinária • anexo',4,'1360 760 1392 775 1387 786 1355 772')
for k,s in enumerate(['1052 839 1074 812 1087 822 1073 843 1068 841 1063 848','1139 862 1143 851 1173 862 1168 873','1144 905 1173 878 1180 883 1186 875 1201 890 1189 904 1176 902 1158 920']):
 add('Zoológico • pavilhão '+str(k+1),5,s)

# Each screen uses north-up Web Mercator. Convert its units to original image units.
def south_area(g):
 return affinity.affine_transform(g,[1.032,0,0,1.032,467.4,690.0])
def west_area(g):
 return affinity.affine_transform(g,[.8,0,0,.8,-809.,67.])
original=boundary
# Vargas runs around S, continuing along Quirino Boch(i)uva up to the roundabout.
vargas=smooth('337 332 332 385 331 400 329 527 331 666 333 815 336 1027')
quirino=smooth('336 1027 435 1019 526 1011 571 998 613 972 644 935 662 896 671 851 670 785 663 673 656 554 654 435 653 342 659 285')
s_end=Polygon([*vargas.coords,*list(quirino.coords)[1:],(600,316),(549,249),(462,293),(384,308)])
# The western clinical precinct extends from the HG block eastwards to the existing roundabout.
br=smooth('293 181 274 253 268 353 266 469 267 577')
joao=smooth('293 181 341 177 391 157 433 146 467 150 500 170')
atilio=smooth('500 170 577 245 669 333 714 382 732 432 738 502 742 563')
vignoli=smooth('267 577 379 572 509 569 612 563 742 563')
link=smooth('738 502 767 534 796 548 853 551 944 547 1018 546 1042 547')
west=Polygon([*br.coords,*list(vignoli.coords)[1:],(742,535),(771,556),(803,563),(1055,557),(1110,532),(1122,351),(1137,224),(1175,164),(1175,54),(941,54),(912,152),(909,300),(823,293),(810,327),(750,313),(751,216),(726,216),(711,336),(681,338),*list(atilio.coords)[2::-1],*list(joao.coords)[-2::-1]])
# limit the northern edge to the clinical buildings and their access
west=west.buffer(0).union(Polygon([*atilio.coords,*list(vignoli.coords)[-2::-1],*list(br.coords)[-2::-1],*list(joao.coords)[1:]]).buffer(0))
boundary=merge([original,south_area(s_end.buffer(9)),west_area(west.buffer(10))]).simplify(.5)
assert boundary.geom_type=='Polygon' and not boundary.interiors
blocks[21]=('CETEC • Escola de Ensino Médio',10,south_area(poly('367 439 443 438 442 372 450 360 449 348 474 346 475 391 471 392 472 463 367 465')))
def S(name,h,txt):add(name,h,south_area(poly(txt)))
def W(name,h,txt):add(name,h,west_area(poly(txt)))
S('Bloco B',12,'484 335 510 333 513 465 485 466')
S('Bloco B • ala leste',11,'546 386 591 380 598 421 601 422 602 430 598 431 601 446 553 452')
S('Bloco B • anexo sul',7,'554 452 570 450 570 456 609 451 613 479 568 484 567 482 558 483')
S('Anexo junto ao Bloco B',4,'538 365 547 365 549 381 538 381')
S('Galpão Crioulo',6,'526 601 528 583 545 567 557 565 568 572 555 605 538 612')
S('Anexo do Galpão Crioulo',5,'575 512 591 511 585 568 569 566')
S('Bloco A • Reitoria e Administração',13,'363 699 425 669 441 698 409 714 421 737 411 742 437 795 449 789 445 781 463 772 479 804 473 807 504 869 474 884 480 894 517 872 533 905 475 933 382 743')
S('Bloco Anatômico',11,'536 847 599 833 608 883 614 884 616 899 611 900 616 930 587 937 590 954 561 960 556 941 554 941')
S('Bloco S',14,'366 981 360 981 360 976 366 975 364 955 374 954 374 947 448 941 457 924 470 934 469 946 542 940 544 961 549 961 549 971 554 971 554 981 548 983 548 989 449 997 449 994 418 996 418 1000 370 1004')
S('Anexo leste • ala norte',7,'613 729 646 726 651 793 619 796')
S('Anexo leste • passagem',4,'639 795 655 795 656 814 609 820 606 813 640 809')
S('Anexo leste • ala sul',6,'604 828 628 823 631 837 646 833 650 856 636 860 634 865 610 870')
S('Anexo do CETEC',3,'344 365 355 365 356 375 344 375')
# Hospital, wings and connection towards the main campus
W('Hospital Geral de Caxias do Sul',22,'325 462 333 462 333 454 378 454 378 449 410 449 410 438 583 438 584 525 482 526 482 510 439 510 439 527 401 527 401 537 398 542 386 542 382 537 382 528 335 528 335 511 325 511')
W('HG • ala leste',17,'584 484 696 483 697 519 585 525')
W('HG • ligação leste',10,'584 450 633 448 633 456 648 456 648 474 671 473 671 468 696 468 696 482 584 483')
W('HG • pavilhão norte',16,'385 375 426 375 427 356 588 360 586 423 465 421 465 431 426 430 426 428 385 428')
W('HG • ala nordeste',9,'593 412 613 411 612 397 637 395 643 401 643 410 710 406 712 428 594 434')
W('HG • anexo técnico',5,'672 461 681 461 680 433 708 432 710 464 672 466')
W('HG • anexo oeste',8,'313 372 365 371 366 413 313 414')
W('HG • setor noroeste',12,'319 285 343 260 349 265 373 225 409 265 419 265 468 314 462 324 466 339 404 349 397 355 344 313 346 310')
W('HG • apoio noroeste',6,'449 288 467 265 488 282 472 300 480 308 470 313')
W('HG • anexo central',5,'477 310 511 317 496 341 471 337')
W('HG • setor norte',8,'417 222 428 208 433 212 444 198 440 195 455 182 461 186 468 177 517 222 490 257 481 250 493 234 480 225 473 234 465 227 442 252 426 237 426 230')
W('HG • apoio leste',6,'522 296 550 260 557 265 551 273 561 280 566 276 580 287 566 305 560 302 544 327 526 312 529 307')
W('HG • serviços',5,'574 318 594 297 624 325 610 342 611 368 591 369 591 335')
W('EETCS',12,'771 389 842 388 845 477 774 478')
W('Anexo da EETCS',6,'823 314 839 311 839 305 859 303 863 349 847 350 845 364 836 362')
W('Centro Clínico UCS • Bloco 15',13,'926 175 959 175 959 227 983 227 983 262 960 262 960 269 983 269 983 301 959 301 959 308 998 308 998 344 960 344 960 351 998 351 998 386 960 386 960 394 986 394 986 428 933 428 933 393 944 393 944 386 927 386 927 351 945 351 945 344 927 344 927 307 944 307 944 301 928 301 928 268 944 268 944 262 927 262 927 226 942 226 942 208 926 208')
W('Bloco L',10,'951 68 1085 66 1085 91 1163 90 1163 126 1083 127 1083 101 1072 101 1073 150 1032 150 1032 159 1056 159 1056 204 1002 203 1000 122 1017 122 1017 101 951 101')
W('Centro Clínico • anexo',4,'987 230 1002 230 1002 241 987 241')
new_roads=merge([south_area(merge([vargas.buffer(5.6),quirino.buffer(5.8)])),
 west_area(merge([br.buffer(11.4),joao.buffer(6.2),atilio.buffer(6.8),vignoli.buffer(6.8),link.buffer(6.8),strip('1065 232 1113 213 1148 172 1185 145',10)]))])
roads=merge([roads,new_roads]).difference(merge([Point(x,y).buffer(r-w/2) for x,y,r,w in circles]))
new_access=south_area(merge([strip(t,w,c) for w,c,t in [
 (7,1,'551 254 538 304 531 390 540 510 533 553 504 608 454 649 376 674 331 683'),
 (7,1,'598 317 609 365 624 447 627 481 617 496 585 504 540 511'),
 (8,0,'609 499 605 524 584 580 556 622 532 647 526 662 531 732 561 777 569 832'),
 (7,1,'562 776 588 771 603 763 605 745'),
 (6,0,'332 796 361 796 382 789 388 773 369 744'),
 (6,0,'331 380 418 379 420 400 413 414 399 418 374 417 374 380')]]))
new_paths=south_area(merge([strip(t,5) for t in ['333 891 405 936 433 939 451 934','438 692 515 639 548 634','439 699 461 733','540 511 582 505']]))
hospital_access=west_area(merge([strip(t,w,c) for w,c,t in [
 (11,0,'855 551 859 519 856 395 851 379 831 366 810 347 733 326 731 318 738 231'),
 (5,0,'942 545 938 446 942 433 986 432 1022 394 1051 378 1053 282 1067 232 1014 232 1016 308'),
 (7,0,'266 429 308 430 338 435 365 433 383 432'),
 (5,0,'284 383 307 361 379 358 401 354'),
 (5,0,'742 508 716 530 597 539 436 549 310 553 268 559')]]))
secondary=merge([secondary,new_access,hospital_access])
paths=merge([paths,new_paths])
parking=merge([parking,west_area(poly('1004 231 1076 225 1072 392 1003 367')),west_area(poly('292 535 377 535 410 545 710 527 712 554 293 569'))])
assert len(blocks)==65,len(blocks)
# Trim access polygons at the modeled building footprints.
footprints=merge([g for n,h,g in blocks])
secondary=secondary.difference(footprints.buffer(.35))
paths=paths.difference(footprints.buffer(.35))
chapel=south_area(Point(399,520))

# Detailed survey, aerial references at z19 in local screen coordinates
def local(dx,dy):
 return lambda g: affinity.affine_transform(g,[1/1.846,0,0,1/1.846,dx/1.846,dy/1.846])
P=local(35.2,527.2)
L=local(1827.2,527.2)
H=local(-1244.8,271.2)
T=local(1059.2,1807.2)
def replace(i,g,h=None):
 n,o,_=blocks[i-1]
 blocks[i-1]=(n,h or o,g)
def regular(x,y,r,n,a):
 alpha=np.radians(a)+2*np.pi*np.arange(n)/n
 return Polygon(np.column_stack([x+r*np.cos(alpha),y+r*np.sin(alpha)]))
replace(14,P(poly('532 581 568 530 628 546 672 509 713 527 746 612 731 674 694 714 622 729 567 701 542 662')),5)
replace(11,P(poly('641 349 668 316 698 298 739 297 769 320 783 351 768 403 725 431 679 423 652 393')),4)
replace(5,P(poly('486 246 499 247 512 284 529 307 519 317 499 291')),4)
replace(12,P(poly('926 295 983 296 992 304 1023 308 1034 298 1109 298 1109 410 1077 410 1075 493 1109 494 1117 578 1022 578 1022 550 938 550 938 491 912 491 912 406 926 406')))
replace(28,L(poly('425 560 464 560 498 589 490 615 476 615 477 641 497 648 484 677 438 678 438 660 416 660 416 626 425 626')))
# HG: recessed central bridge and rear pavilion
replace(48,H(poly('237 533 262 533 262 512 348 512 348 533 373 533 373 547 450 547 450 532 572 532 572 513 613 513 613 595 449 598 449 570 363 570 363 602 237 607')))
replace(51,H(poly('325 405 359 405 359 378 488 378 488 372 533 372 533 383 620 383 620 462 495 464 495 469 390 469 390 481 363 481 363 475 325 475')))
replace(55,H(poly('216 280 277 204 340 246 301 291 320 305 355 260 385 281 312 363 271 330 291 304 273 294 256 315')))
add('HG • ligação triangular',7,H(poly('326 363 387 286 404 285 435 326 435 353 343 376')))
replace(43,T(poly('478 1280 568 1273 568 1278 660 1270 672 1262 816 1247 834 1335 675 1351 667 1356 571 1361 570 1357 480 1367')))
replace(22,T(poly('489 299 631 299 628 157 671 154 693 182 695 339 663 339 643 324 489 325')))
replace(35,T(poly('710 113 760 108 772 335 717 338')))
# Lake promenades and piers
water[1]=L(poly('448 318 679 320 688 359 703 416 732 492 713 563 681 577 681 618 651 646 523 634 518 625 520 572 602 571 630 553 626 532 601 521 508 525 487 530 424 503').buffer(6).buffer(-6))
water[2]=L(poly('399 699 421 684 578 679 626 684 654 695 652 716 610 783 559 855 499 891 417 900 339 875 345 841 366 793 381 746').buffer(10).buffer(-10))
pier=L(merge([strip('364 753 457 779',11),poly('435 759 470 754 481 800 447 805')]))
pier2=L(poly('473 554 506 530 570 530 565 562 509 562 478 586'))
pitch=L(box(91,233,319,630))
ax=LineString([(205,232),(205,631)])
track=L(ax.buffer(162).difference(ax.buffer(122)))
sports=merge([L(ax.buffer(122)),L(box(451,17,526,148)),L(box(477,155,558,304)),poly('972 176 1060 133 1114 239 1025 284')])
racing=L(merge([ax.buffer(r).boundary.buffer(.67) for r in [122,132,142,152,162]]))
mark=L(merge([box(91,233,319,630).boundary.buffer(1.05),strip('91 431 319 431',2),ring(205,431,35,2),*[box(127,y,283,y+62).boundary.buffer(1) for y in [233,568]],*[box(170,y,240,y+20).boundary.buffer(1) for y in [233,610]],box(457,24,520,142).boundary.buffer(1),strip('457 83 520 83',2),box(483,162,552,298).boundary.buffer(1),strip('483 230 552 230',2),ring(517,230,12,2)]))
mark=merge([mark,racing])
secondary=secondary.difference(L(box(0,-25,405,806))).difference(L(ax.buffer(164)))
secondary=merge([secondary,L(strip('391 156 390 310 379 501 377 649 365 688 307 786 205 871',12)),L(strip('376 674 422 670 568 664 696 674',13))])
plaza=P(merge([Point(444,374).buffer(103),poly('182 349 346 331 423 313 461 265 496 276 523 323 546 345 545 412 505 445 450 482 399 526 354 530 349 466 174 470'),poly('475 457 549 405 627 420 675 456 634 525 597 547 513 496'),poly('634 347 685 273 767 255 800 342 816 385 773 465 722 496 673 446')]))
pool=P(merge([Point(446,373).buffer(34),poly('397 366 440 341 444 407 395 406'),box(265,375,371,411)]))
radial=P(merge([ring(446,373,72,2.5),ring(446,373,99,2),*[LineString([(446,373),(446+100*np.cos(t),373+100*np.sin(t))]).buffer(1.05) for t in np.arange(8)*np.pi/4]])).difference(pool)
steps=[]
for j in range(5):
 a=np.linspace(3.70,4.91,17)
 r=44+7*j
 steps.append(P(LineString(np.column_stack([617+r*np.cos(a),543+r*np.sin(a)])).buffer(3,cap_style=2)))
walks=[P(strip('488 241 513 286 535 310 575 337 659 363',16)),P(strip('708 494 732 451 761 420',25)),P(strip('909 389 905 337 899 290',13)),P(strip('944 113 945 81',18)),P(strip('1151 124 1173 155 1218 179 1265 193 1325 200 1407 220 1506 263 1546 321',17)),T(strip('505 142 601 131 646 157',13)),T(strip('695 264 721 264',11)),H(strip('410 545 435 504 436 462',10))]
roof14=P(poly('567 594 605 574 640 573 674 589 693 635 668 672 627 687 589 667'))
roof11=[P(regular(712+34*np.cos(t),366+34*np.sin(t),34,6,15)) for t in np.arange(6)*np.pi/3]+[P(regular(712,366,28,6,15))]
footprints=merge([g for n,h,g in blocks])
walks=[w.difference(footprints) for w in walks]
paths=merge([paths,*walks,P(strip('180 450 385 437 429 439 486 451 579 493 621 540',13)),L(strip('384 757 346 797 278 853 181 900',10)),L(strip('409 502 426 302 681 306 701 357',9)),T(strip('450 250 466 337 565 359 613 323',8)),H(strip('195 471 331 466 414 500 619 484 807 475',10))]).difference(footprints).difference(track).difference(merge(water))
secondary=secondary.difference(footprints).difference(merge(water))
# Planted masses follow visible groups, with stylized trees for the viewer
wood=merge([poly(s) for s in [
'83 238 193 192 303 196 338 282 276 310 236 286 191 350 164 326 159 238',
'86 348 167 342 215 275 225 378 207 450 102 442',
'266 250 321 276 371 461 325 435 292 385',
'458 210 572 204 685 193 757 174 737 248 617 325 580 325 599 241',
'591 383 692 340 798 310 801 406 644 439 562 431',
'435 519 519 513 574 602 666 625 695 685 626 713 521 690 465 630',
'347 745 491 680 710 662 735 767 645 809 544 828 423 922 353 942 300 914',
'859 276 969 326 995 419 969 458 903 432',
'877 458 993 449 983 677 1028 751 960 792 917 684 890 601',
'1000 784 1078 727 1163 711 1226 776 1320 729 1280 887 1206 944 1128 958 1061 904',
'1083 199 1290 232 1333 310 1240 382 1164 320',
'1298 378 1340 320 1419 457 1393 530 1370 457',
'633 694 749 676 766 808 693 839 658 791',
'717 184 831 146 936 161 890 222 855 274 831 206']]+
 [T(poly("455 343 797 347 791 495 696 656 494 793 453 661")),T(poly("540 885 697 1190 498 1251 444 1105")),T(poly("684 717 853 636 982 519 1006 869 936 1028 779 1135 630 965")),T(poly("855 453 981 411 996 717 912 678")),H(poly("502 146 572 118 895 149 891 374 713 351 629 273 542 254")),west_area(poly("860 310 926 267 918 481 956 519 874 526")),west_area(poly("1000 221 1094 216 1094 350 1047 370 1018 330"))])
wood=wood.intersection(boundary.buffer(-7)).difference(merge([footprints,roads,secondary,parking,sports,track,plaza,paths,*water]).buffer(4)).buffer(-5).buffer(5).simplify(2)
stalls=[]
for x,y,n in [(688,466,32),(723,466,33),(757,466,39),(803,466,42),(675,465,33),(710,465,33),(745,465,33),(781,465,39),(821,465,42)]:
 for j in range(n):
  yy=y+5.3*j
  stalls.append(strip(f'{x-5} {yy} {x+5} {yy}',.37))
for y,x0,n in [(844,522,33),(877,497,43),(910,477,54),(735,242,21)]:
 for j in range(n):
  xx=x0+5.3*j
  stalls.append(strip(f'{xx} {y-5} {xx} {y+5}',.38))
paint=merge(stalls).intersection(parking).difference(secondary.buffer(1))
crossings=merge([affinity.rotate(merge([box(x-9,y+2*i-5,x+9,y+2*i-4) for i in range(6)]),a,origin=(x,y)) for x,y,a in [(68,422,0),(162,646,-24),(515,942,90),(810,1153,0),(811,1094,0),(210,728,-10),(-592,452,0),(1152,1062,0)]]).intersection(roads)

from revisao_maps import revisar
walks,paths,secondary,parking,sports,mark,wood,paint,paving=revisar(
    blocks,add,replace,poly,strip,merge,walks,paths,secondary,parking,
    sports,mark,wood,paint,boundary,water,roads)

# Segunda leitura de Mapa e Satélite. A Graziotin passa dentro do novo
# limite. A via mais larga segue para leste, o caminho fino volta ao lago.
boundary_anterior=boundary
rua_leste='1255 177 1369 108 1444 63 1475 53 1511 63 1554 100 1578 141 1588 209 1592 262 1602 289'
trilha='1602 289 1606 319 1622 361 1628 404 1620 447 1590 521 1564 558 1518 595 1482 635 1462 645 1429 641 1387 620'
arco=smooth(rua_leste)
retorno=smooth(trilha)
leste=Polygon([*arco.coords,*list(retorno.coords)[1:],(1363,606),(1407,475),(1394,407),(1227,173)])
boundary=merge([boundary,leste.buffer(7),arco.buffer(10)])
assert boundary.geom_type=='Polygon' and not boundary.interiors
roads=merge([roads,arco.buffer(4.5),strip('1210 109 1255 177 1320 271 1368 348 1407 402 1425 451 1427 490 1418 537 1375 658',14,True)])
ramal=strip('1427 491 1478 491 1478 458',10)
secondary=merge([secondary,ramal,strip('1370 675 1382 688 1363 727',7),
                 strip('1283 216 1301 205',8),strip('1343 307 1374 287',7)])
# Contornos identificados no mapa, ajustados à direção das cumeeiras.
add('Pavilhão leste • norte',10,'1293 178 1366 133 1392 176 1365 193 1384 224 1337 252')
add('Pavilhão leste • sul',10,'1353 253 1406 221 1459 306 1406 338')
add('Clínica Veterinária de Grandes Animais',7,'1456 385 1494 387 1492 453 1454 451')
add('Instituto Hospitalar Veterinário • Grandes Animais • Bloco 47/56',6,
    '1495 440 1522 440 1522 493 1539 494 1539 520 1522 521 1522 549 1493 548')
add('Anexo ao sul do setor de Grandes Animais',5,'1448 572 1473 571 1474 602 1448 603')
add('Cobertura junto ao pátio veterinário',3,box(1463,539,1490,545))
add('Restaurante Universitário • ala norte',5,'767 767 791 754 800 769 776 782')
add('Apoio junto ao estacionamento central',3,box(779,719,789,744))
add('HG • cobertura junto à entrada leste',4,box(-322,489,-291,499))
def renomear(i,nome):
 blocks[i-1]=(nome,*blocks[i-1][1:])
for i,nome in {
 3:'Bloco E',8:'Pavilhão ao norte do UCS Cinema',16:'Decake • Confeitaria e Cafeteria',
 17:'Restaurante Universitário',18:'Bloco D',20:'Alas entre os blocos C, D e V',
 28:'Nexus Vet • Reabilitação Animal',29:'Bloco 46 • Faculdade de Veterinária',
 30:'Bloco 46 • Instituto Hospitalar Veterinário',68:'UCS Cinema',
 69:'Edifício junto ao TecnoUCS'}.items():renomear(i,nome)
# A imagem mostra a ponta sul do teatro mais larga e o volume junto
# ao lago com recortes na fachada a oeste.
replace(15,poly('244 758 296 750 297 757 335 751 345 807 301 814 311 891 261 898 251 837 255 835'))
replace(28,poly('1220 589 1242 589 1259 603 1255 619 1249 619 1253 639 1246 640 1246 653 1227 653 1227 643 1216 643 1216 626 1220 626'))
# Recuo na cobertura do IHV do Bloco 46 e térreo do restaurante.
replace(30,poly('1309 850 1333 856 1334 853 1357 861 1336 933 1290 924'))
replace(17,poly('771 786 800 771 811 794 783 810'))
footprints=merge([g for n,h,g in blocks])
wet=merge(water)
patio_vet=poly('1428 454 1494 454 1492 539 1462 539 1454 512 1425 506')
patio_leste=poly('1259 180 1297 162 1341 252 1374 235 1384 242 1357 262 1376 291 1346 317')
patio_zoo=poly('1198 942 1237 882 1310 774 1344 786 1287 941')
patio_sul=south_area(poly('346 377 466 371 462 452 346 455'))
paving=merge([paving,patio_vet,patio_leste,patio_zoo,patio_sul,
              poly('-554 477 -344 469 -245 480 -243 509 -530 521'),
              poly('200 294 295 279 298 296 233 312'),
              poly('613 331 640 329 676 389 645 392')]).intersection(boundary).difference(merge([wet,footprints,roads,track]))
parking=merge([parking,box(1478,461,1493,538),poly('1354 688 1393 702 1413 750 1360 760 1329 733'),
               poly('1220 922 1296 826 1306 834 1284 919'),
               poly('838 1093 908 1083 911 1134 839 1134'),
               box(386,369,503,416),box(362,280,427,370),
               box(-13,240,54,366)]).difference(merge([footprints.buffer(2),roads,wet,plaza]))
# Faixas vegetadas, ligações de pedestres e trechos cobertos reconhecíveis.
canteiros=merge([box(736,476,741,685),box(777,478,782,671),box(807,473,812,653),
                 strip('428 270 436 313 451 338',6),strip('287 719 405 712',4)])
canteiros=canteiros.intersection(parking).difference(secondary.buffer(1))
parking=parking.difference(canteiros)
paving=paving.difference(parking)
walks.extend(strip(t,w).difference(footprints) for t,w in [
 ('393 405 399 422 414 445 427 459',6),('282 390 330 376',6),
 ('348 450 374 473',8),('516 349 565 346 616 346 643 338',9),
 ('831 448 855 434 880 426',8),('683 780 744 820',10),
 ('842 1072 889 1069 913 1064 932 1051',6),('949 1128 963 1128',7)])
paths=paths.difference(box(1302,419,1418,549))
paths=merge([paths,*walks,retorno.buffer(2.5),*[strip(t,w) for t,w in [
 ('1404 568 1450 578',4),('1385 618 1446 622 1460 602',4),
 ('1420 447 1397 458 1358 456 1315 454 1250 454 1221 463 1202 578 1219 601',5),
 ('1251 646 1358 650 1372 633 1396 555 1393 534 1378 496 1365 455',5),
 ('1047 307 1081 297 1131 303 1180 337 1196 377 1191 615 1172 680 1143 708 1090 728 1053 714 1003 676 997 415 1008 362',5),
 ('1175 717 1216 763 1263 780 1307 765 1332 719',4),
 ('1061 822 1077 806 1136 774 1165 797 1197 860 1174 891 1205 923',4),
 ('1217 901 1254 854 1297 829 1331 815',5),('1064 824 1064 864 1128 865 1158 864 1187 882',4),
 ('1363 897 1386 821 1400 761 1375 736',4),
 ('928 1162 967 1177 1007 1192 1049 1193 1067 1207',5),
 ('877 1226 901 1196 926 1155',5),('829 1616 910 1652 958 1655 1014 1648 1044 1634',6),
 ('815 1032 817 1134 819 1231 827 1366 827 1511 830 1649',5),
 ('742 917 734 901 741 879 736 846 767 822',4),
 ('503 825 522 813 563 803 590 779 605 769',4),
 ('319 797 369 734 432 696 473 662',5),
 ('-544 482 -467 479 -452 464 -413 479 -343 478 -305 502 -233 494',6),
 ('-251 411 -229 422 -218 478 -179 492 -138 488 -117 469',4),
 ('-132 452 -116 433 -105 381 -67 365',4),
 ('-51 410 -43 481 30 472',5)]]]).difference(merge([wet,track,footprints])).intersection(boundary)
# A superfície de cada cruzamento pertence à via principal. Os caminhos
# auxiliares só delimitam clareiras na vegetação, sem piso na maquete.
secondary=secondary.difference(merge([wet,footprints.buffer(.4),roads]))
# A quadra de areia é uma só. As duas superfícies contíguas têm tons distintos.
areia=poly('1234 260 1265 228 1309 281 1278 295 1240 294')
saibro=box(1236,297,1272,368)
quadra=box(1245,371,1294,452)
esportes_leste=merge([areia,saibro,quadra])
sports=merge([sports.difference(box(1201,177,1333,456)),esportes_leste])
mark=merge([mark.difference(box(1201,177,1333,456)),
            saibro.buffer(-4,join_style=2).boundary.buffer(.48),
            box(1241,313,1267,351).boundary.buffer(.46),strip('1237 332 1271 332',1),
            strip('1254 313 1254 351',.7),box(1250,376,1289,447).boundary.buffer(.5),
            strip('1250 411 1289 411',1),ring(1269,411,8,.9),
            strip('1244 243 1285 289',1),strip('1232 270 1282 250',.8)]).intersection(merge([sports,track]))
# Margem do lago pequeno e plataforma estreita visível na ponta sul.
plataforma=box(1289,572,1312,589)
pier2=merge([pier2,plataforma])
pier3=merge([strip('509 822 513 800',4),Point(513,799).buffer(4,quad_segs=2)])
crossings=merge([crossings,*[affinity.rotate(merge([box(x-8,y+i*1.9-5,x+8,y+i*1.9-4) for i in range(6)]),a,origin=(x,y))
 for x,y,a in [(1423,503,12),(1162,77,116),(1278,211,146),(1318,267,146),(122,565,-24),(211,756,-4),(-19,504,90),(70,436,0),(-592,498,0),(997,170,65),(1377,649,19)]]]).intersection(roads)
baias=[]
for x,y,n,a in [(1485,469,13,0),(1376,706,7,26),(1401,728,5,24),(1279,857,11,31),
                (867,1126,9,-90),(842,1100,6,0),(12,248,21,1),(39,250,20,3),
                (378,314,12,-12),(407,355,13,-102),(410,387,15,-102),(418,414,15,-102)]:
 for j in range(n):
  baias.append(affinity.rotate(box(x-5,y+5.4*j,x+5,y+5.4*j+.5),a,origin=(x,y)))
paint=merge([paint,*baias]).intersection(parking).difference(secondary.buffer(.8))
wood=merge([wood,leste.difference(merge([box(1424,445,1507,556),box(1384,535,1495,625),patio_leste])),
            poly('1191 118 1248 134 1282 185 1247 215 1217 207'),
            poly('1308 299 1376 358 1415 430 1396 455 1358 426'),
            poly('1009 710 1101 744 1158 707 1146 759 1081 794 1001 772'),
            poly('531 608 677 634 676 702 581 757 480 694')])
wood=wood.intersection(boundary.buffer(-6)).difference(merge([footprints,roads,secondary,parking,sports,track,plaza,paths,wet,paving,pier3]).buffer(5)).buffer(-2).buffer(2).simplify(1)
