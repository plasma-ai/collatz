Numéro d'ordre : 952 Troisième édition 2017

## **THÈSE**

PRÉSENTÉE

#### À L'UNIVERSITÉ BORDEAUX I

POUR OBTENIR

#### LE TITRE DE DOCTEUR EN MATHÉMATIQUES

PAR PHILIPPE DUMAS

RÉCURRENCES MAHLÉRIENNES, SUITES AUTOMATIQUES, ÉTUDES ASYMPTOTIQUES.

Soutenue le 2 Septembre 1993, devant le jury composé de :

Michel MENDÈS FRANCE Président

Jean-Paul ALLOUCHE Directeur de thèse

Jean BERSTEL Rapporteur

 $\begin{array}{c} \text{Louis COMTET} \\ \text{Philippe FLAJOLET} \end{array}$ 

Gérald TENENBAUM Rapporteur

## RECURRENCES MAHL ´ ERIENNES, ´ SUITES AUTOMATIQUES, ETUDES ASYMPTOTIQUES. ´

#### Philippe Dumas

Projet Algorithmes INRIA Rocquencourt BP 105 78153 Le Chesnay Cedex France Philippe.Dumas@inria.fr

#### Avant-propos

Il n'est gu`ere de notion plus banale que la num´eration de position utilis´ee depuis quelque quarante si`ecles [\[44\]](#page-229-0) pour coder les nombres entiers. Cependant cette structure si pauvre cache des tr´esors et la raison essentielle en est son ubiquit´e : nous employons tous cette notation et c'est souvent avec elle que nous exprimons les propri´et´es des nombres. Ainsi en arithm´etique la preuve par neuf utilise-t-elle un calcul simple sur les ´ecritures d´ecimales ou encore, pour donner un exemple plus sophistiqu´e, un nombre comme trois cent cinquante mille deux cent cinquante six est somme de trois carr´es d'entiers parce que son ´ecriture binaire, 1010101100000110000, se termine par le bloc 011 suivi d'un nombre pair de 0. Cette richesse aura pour nous une source compl´ementaire, qui est la puissance d'une id´ee simple, la bissection. Diviser un probl`eme en deux pour le traiter plus facilement est une id´ee fondamentale, qui est `a la base des algorithmes diviser pour r´egner. Ainsi pour trier par ordre alphab´etique la liste des passagers d'un avion, une m´ethode rapide consiste `a s´eparer la liste en deux parties `a peu pr`es ´egales, `a trier s´epar´ement chacune d'elles puis `a fusionner ces deux demi-listes tri´ees. Le nombre de comparaisons effectu´ees entre les noms des passagers d´epend de l'´ecriture binaire du nombre de passagers.

La repr´esentation des entiers fait intervenir la th´eorie des langages formels : un chiffre est une lettre d'un alphabet particulier et l'´ecriture d'un nombre est un mot sur cet alphabet. Les ´ecritures d'entiers sont les mots qui ne commencent pas par un z´ero. Comme le fait remarquer J. Berstel [\[12\]](#page-228-0), chaque avanc´ee de la th´eorie des langages s'est refl´et´ee dans des concepts li´es `a la num´eration. On a ainsi vu fleurir les concepts d'ensemble reconnaissable de nombres, puis de suite automatique. Ces notions ont ´et´e illustr´ees par deux types d'exemples, soit directement li´es `a la num´eration, comme la suite de Thue-Morse qui donne la parit´e du nombre de 1 dans l'´ecriture binaire d'un entier, mais ils restent alors `a l'int´erieur de la th´eorie, soit des exemples exog`enes comme les suites de pliage de papier, qui ´enum`erent les plis d'une bande de papier que l'on a pli´ee sur elle mˆeme un grand nombre de fois puis red´epli´ee. Ces exemples sont tout `a fait intriguants et excitants mais demeurent souvent cantonn´es dans le domaine de la curiosit´e intellectuelle. La raison essentielle en est que les suites automatiques ne prennent qu'un nombre fini de valeurs ; elles permettent seulement de repr´esenter des ph´enom`enes dont la complexit´e surpasse l´eg`erement celle des ph´enom`enes p´eriodiques.

La notion de suite B-r´eguli`ere lib`ere les suites automatiques des contraintes de finitude au prix d'un effort minime et rapidement compens´e par un formalisme alg´ebrique agr´eable. D'objets curieux, elles passent `a un statut de concept utile que tout informaticien devra bientˆot connaˆıtre, car la strat´egie diviser pour r´egner, que nous ´evoquions plus haut, fait naturellement apparaˆıtre des suites 2-r´eguli`eres. L'´etude de ces suites se d´eroule comme un long fleuve tranquille et fait ´emerger une classe plus g´en´erale de suites, les suites mahl´eriennes, dont le prototype est la suite du nombre de partitions binaires, qui comptent le nombre de fa¸cons d'´ecrire un entier comme somme de puissances de deux. Celles-ci constituent v´eritablement le sujet de cette th`ese. Elles nous ont attir´e par leur aspect de prime abord d´eroutant, qui finalement s'ordonne sous l'effet de l'alg`ebre, et aussi par la vari´et´e des techniques employ´ees dans leur analyse, qui vont d'arguments tout `a fait ´el´ementaires `a des m´ethodes sophistiqu´ees de th´eorie analytique des nombres. Nous toucherons ainsi `a la th´eorie des langages, l'algorithmique, la combinatoire, l'arithm´etique en employant l'alg`ebre lin´eaire, l'arithm´etique des polynˆomes, l'analyse complexe et le calcul asymptotique. Notre th`ese et notre plaisir sont en fait bien l`a, dans cette unit´e, dans ce passage, cette traduction d'une notion, d'un domaine `a un autre, dans l'illustration d'un concept ´elev´e par un exemple commun mais vu sous un jour nouveau.

## Introduction

Cette th`ese a pour objet l'´etude d'une classe de s´eries enti`eres solutions de certaines ´equations fonctionnelles lin´eaires, dites de Mahler. Une sous-classe importante est constitu´ee des s´eries Br´eguli`eres qui sont li´ees `a la num´eration en base B.

Les s´eries mahl´eriennes forment une alg`ebre stable par d´erivation et contenant les fractions rationnelles, analogue des s´eries holonomes de l'alg`ebre diff´erentielle. Pour celles-ci l'op´erateur de base est la d´erivation et pour les s´eries mahl´eriennes l'op´erateur fondamental est la substitution de z <sup>B</sup> `a z, ce qui traduit en pratique une relative invariance d'´echelle par rapport `a la taille des structures concern´ees. Elles unifient plusieurs domaines. Elles apparaissent en effet en combinatoire dans des probl`emes de comptage de mots ou dans l'´enum´eration de partitions d'entiers contraintes. On les rencontre aussi en analyse d'algorithmes o`u fleurissent les r´ecurrences diviser pour r´egner, pour lesquelles le principe mˆeme est de jouer sur un ph´enom`ene d'´echelle. Enfin elles se r´eduisent aux s´eries alg´ebriques si le corps de base est fini et l'entier B est la caract´eristique du corps.

Ce dernier point, ´evident en lui mˆeme, est important car il ouvre la porte `a toute la litt´erature sur les suites automatiques `a valeurs dans un corps fini. Les s´eries g´en´eratrices de ces suites sont en effet alg´ebriques sur le corps des fractions rationnelles, d'apr`es le th´eor`eme de Christol, Kamae, Mend`es France et Rauzy. L'extension des s´eries automatiques aux s´eries B-r´eguli`eres, due `a Allouche et Shallit, am`ene `a reprendre le lien entre s´eries automatiques et s´eries alg´ebriques. Les s´eries Br´eguli`eres sont la traduction des s´eries rationnelles en ind´etermin´ees non commutatives de la th´eorie des langages par l'interm´ediaire de la num´eration en base B. A ce titre elles h´eritent de tout un ` appareillage alg´ebrique plaisant et efficace, comme les repr´esentations lin´eaires, la matrice de Hankel ou la condens´ee, analogue de la notion de densit´e pour les langages. Les s´eries B-r´eguli`eres sont mahl´eriennes, comme nous l'avons d´ej`a indiqu´e, et la r´eciproque est vraie moyennant une condition simple. Il en r´esulte que les r´ecurrences diviser pour r´egner sont dans leur majorit´e B-r´eguli`eres et cela fournit un grand champ d'application de cette notion.

L'´etude des s´eries mahl´eriennes pose essentiellement deux probl`emes : d'une part la r´esolution des ´equations mahl´eriennes, d'autre part l'asymptotique des coefficients des s´eries mahl´eriennes complexes. La r´esolution des ´equations de Mahler lin´eaires repose sur deux types de r´esultat ; d'abord le comportement des fractions rationnelles vis-`a-vis de l'op´erateur fondamental, qui structure les polynˆomes en arborescence et met en valeur le rˆole particulier des polynˆomes cyclotomiques en caract´eristique nulle ; ensuite l'arithm´etique des op´erateurs sous-jacents `a ces ´equations, qui est assez similaire `a l'arithm´etique ´el´ementaire des entiers. L'utilisation conjointe de ces deux outils permet de donner des m´ethodes effectives de calcul, par exemple pour obtenir les solutions rationnelles d'une telle ´equation. En ce sens ce travail s'inscrit dans le d´eveloppement actuel du calcul formel qui tend `a automatiser les calculs math´ematiques classiques. Elle fournit aussi des r´esultats qualitatifs ; dans le cas complexe les s´eries mahl´eriennes d´efinissent des fonctions m´eromorphes dans le disque unit´e.

L'analyse asymptotique des suites mahl´eriennes a d´ej`a donn´e lieu `a de nombreux travaux en

combinatoire ou en analyse d'algorithmes. Nous privil´egions une approche globale en introduisant une classification qui donne un grand rˆole aux s´eries B-r´eguli`eres et aux produits infinis mahl´eriens. Les m´ethodes employ´ees sont de deux types, ´el´ementaires, ce qui permet de d´egrossir les probl`emes, ou sophistiqu´ees comme en th´eorie analytique des nombres et ceci fournit des d´eveloppements asymptotiques complets. Nous traitons en particulier un exemple dans son int´egralit´e, g´en´eralisant ainsi un travail de De Bruijn sur les partitions B-aires, o`u l'on voit fonctionner la m´ethode du cercle dans un cadre inhabituel. Deux points ´emergent particuli`erement : un comportement dominant des suites B-r´eguli`eres li´e aux valeurs propres d'une repr´esentation lin´eaire et des fluctuations p´eriodiques en ´echelle logarithmique cach´ees mais maintenant classiques pour les suites mahl´eriennes disons non triviales.

Le texte est structur´e en trois parties et huit chapitres. La premi`ere partie (chapitres 1 `a 3) porte sur l'alg`ebre des s´eries mahl´eriennes. La deuxi`eme (chapitres 4 `a 6) est consacr´ee aux s´eries B-r´eguli`eres et la troisi`eme (chapitres 7 et 8) concerne l'asymptotique des suites mahl´eriennes.

- 1. Dans le premier chapitre nous nous int´eressons `a des r´esultats techniques surtout utilis´es aux chapitres 3 et 6, comme l'´etude des p´eriodes de fractions rationnelles sur un corps fini dans l'esprit du th´eor`eme de Berlekamp. Nous mettons ainsi en place l'op´erateur fondamental, baptis´e op´erateur de Mahler, et les op´erateurs de section, qui trient les coefficients d'une s´erie suivant le r´esidu modulo B de l'indice et qui seront essentiels dans l'analyse des s´eries B-r´eguli`eres.
- 2. L'arithm´etique des op´erateurs mahl´eriens est d´evelopp´ee dans le chapitre 2. Une division euclidienne unilat´erale permet un traitement similaire `a l'arithm´etique de notre enfance et les notions de pgcd ou de ppcm sont effectives. La non commutativit´e complique un peu la situation mais l'alg`ebre lin´eaire sauve la mise.
- 3. Le chapitre 3 donne les propri´et´es de clˆoture des s´eries mahl´eriennes, montre comment obtenir les s´eries formelles solutions d'une ´equation de Mahler `a une pr´ecision donn´ee et enfin permet de d´eterminer des solutions sous formes closes. Les r´esultats saillants en sont l'existence d'un entier critique qui scinde la r´esolution en deux temps, d'abord un syst`eme lin´eaire en dimension finie puis une ´equation de point fixe ; l'effectivit´e des calculs autant pour les solutions approch´ees que pour les solutions closes ; des cons´equences qualitatives avec par exemple un crit`ere d'Eisenstein. Nous verrons aussi des produits infinis qui se r´eduisent `a des fractions rationnelles comme l'identit´e d'Euler de la th´eorie des partitions.
- 4. Avec le chapitre 4 commence l'´etude des s´eries B-r´eguli`eres et la traduction des propri´et´es des s´eries rationnelles en ind´etermin´ees non commutatives. Il ne pr´esente gu`ere de surprise pour qui est familier de ces s´eries. Nous n'avons pas essay´e d'ˆetre exhaustif mais plutˆot de mettre en valeur le passage d'un type de s´eries `a l'autre. Le point le plus frappant nous semble ˆetre la quantit´e d'exemples naturels qui viennent `a l'esprit quand on ´etudie ces s´eries et nous n'avons pas h´esit´e `a donner une abondante illustration. Insistons cependant sur le fait qu'ici aussi beaucoup de calculs sont effectifs et ont d'ailleurs ´et´e programm´e et ex´ecut´e avec l'aide du calcul formel.
- 5. Une s´erie B-r´eguli`ere est solution d'une ´equation mahl´erienne non triviale et ceci fournit la mati`ere du chapitre 5, dans lequel nous donnons un proc´ed´e de calcul d'une telle ´equation. Nous n'avons pas r´esist´e au plaisir d'ajouter une preuve de ce r´esultat fond´ee sur la stabilit´e par les op´erations rationnelles d'une classe d'op´erateurs ; elle n'est certes pas effective mais met en valeur l'esprit de cette partie.
- 6. Le chapitre 6 a pour but d'´etablir une r´eciproque au r´esultat du chapitre 5. Nous exhibons un crit`ere dont la condition essentielle stipule qu'un certain produit infini mahl´erien est B-r´egulier. Ce crit`ere permet de retrouver et de g´en´eraliser le th´eor`eme de Christol et alii, y compris `a des

anneaux quotients de l'anneau des entiers. Il s'applique aussi dans le corps des complexes et s'´etend `a des s´eries vectorielles, ce qui permet de consid´erer des suites v´erifiant une r´ecurrence exprim´ee suivant le r´esidu modulo une puissance de B, comme il est fr´equent dans la pratique. Le th´eor`eme de Christol et alii n'est ainsi plus confin´e aux corps finis et dans cette nouvelle version s'applique par exemple `a des suites de complexes ou des suites d'entiers r´eduite suivant un certain module.

- 7. Quelques id´ees g´en´erales sur l'asymptotique des suites mahl´eriennes sont expos´ees dans le chapitre 7. Une s´erie mahl´erienne s'´ecrit comme le quotient d'une s´erie B-r´eguli`ere et d'un produit infini mahl´erien et B-r´egulier. Ceci permet d'´etablir une classification qui subdivise cette ´etude difficile en plusieurs sous-probl`emes plus abordables. Le premier concerne les suites B-r´eguli`eres, pour lesquelles nous ´etablissons un lien assez fort entre l'ordre de croissance et le spectre d'une repr´esentation lin´eaire. Nous montrons aussi que la s´erie de Dirichlet associ´ee `a une telle suite se prolonge en une fonction m´eromorphe dans le plan complexe, dont les pˆoles sont assez bien localis´es.
- 8. Le dernier chapitre est consacr´e `a un exemple, un produit infini mahl´erien, pour lequel nous donnons un d´eveloppement asymptotique complet de la suite des coefficients. Ce d´eveloppement fait voir une p´eriodicit´e de nature arithm´etique, ´evidente a priori car le produit infini est li´e `a un polynˆome cyclotomique, mais aussi une p´eriodicit´e plus cach´ee en rapport avec l'invariance d'´echelle. Les techniques utilis´ees sont classiques en th´eorie des nombres, mˆeme si leur emploi est ici un peu exotique : transformation de Mellin, m´ethode de col, formule d'Euler-Maclaurin.
- 9. Enfin un ultime chapitre constitu´e uniquement de dessin est l`a pour r´ejouir notre aimable lecteur et lui fait appr´ecier sans effort les suites mahl´eriennes.

Une th`ese est rarement le fruit d'un travail solitaire et il me faut dire ici ma reconnaissance.

Je suis tout simplement heureux que Michel Mend`es France, Jean-Paul Allouche, Jean Berstel, Louis Comtet, Philippe Flajolet et G´erald Tenenbaum soient les membres du jury. Ils ont ´evidemment inspir´e mon travail et rencontrer chacun d'eux est toujours un plaisir par l'amabilit´e sans faille dont ils font preuve. Je les remercie vivement de leur pr´esence, sp´ecialement Jean Berstel et G´erald Tenenbaum, qui ont accept´e sans rechigner la tˆache de rapporteur.

Mon cher directeur de th`ese, Jean-Paul Allouche, a toujours su m'´ecouter et m'assister. Sa vision de la conquˆete des math´ematiques, sur grand ´ecran, est fascinante et il sait, grˆace `a son sens de l'anecdote, les mettre en valeur, trouver le point excitant, faire jaillir un rapprochement surprenant, ou esp´er´e, toujours avec brio.

L'ambiance du projet Algorithmes de l'Inria a ´et´e un puissant stimulant et la qualit´e de ses membres, leur gentillesse bourrue m'ont grandement aid´e `a mener `a bien ce travail. Je tiens `a remercier particuli`erement Virginie Collette, notre riante secr´etaire, qui ne r´epugne jamais `a remonter ses manches quand on a besoin d'elle et Bruno Salvy qui a fait preuve d'une patience remarquable pour m'apprendre les beaut´es technologiques de notre ´epoque moderne.

Jeanne-Marie m'a support´e avec constance pendant que je courais les math´ematiques et n'a rien n´eglig´e pour je r´eussisse cette entreprise. C'est bien d'elle que l'on peut dire cette th`ese n'existerait pas si . . .

Enfin Philippe Flajolet a eu un apport essentiel dans ce travail, autant par les id´ees qu'il m'a inspir´ees que par ses encouragements amicaux associ´es `a la rigueur dont il est coutumier. Il m'a toujours pouss´e vers le haut et oblig´e `a r´efl´echir sur l'int´erˆet et la place des notions rencontr´ees. Il impr`egne son ´equipe, le projet Algorithmes, de cet esprit. Empruntant `a Jean-Henry Fabre, il pourrait dire : Les choses se pass`erent ainsi. Nous ´etions cinq ou six : moi le plus vieux, leur maˆıtre, mais encore plus leur compagnon et leur ami ; eux jeunes gens `a cœur chaleureux, `a riante imagination, d´ebordant de cette s`eve printani`ere qui nous rend si expansifs et si d´esireux

de connaˆıtre. Devisant de choses et d'autres, par un sentier bord´e d'arbres bien enracin´es, on allait collecter des r´esidus sur les lignes de pˆoles imaginaires, `a l'espacement r´egulier source de comportements r´ecurrents ; on allait franchissant des cols `a l'abrupt relief voir si le terme dominant, juch´e tout l`a haut, l'emporterait bien sur ceux de la vall´ee.

Et maintenant, en route vers ces hauteurs !

## Table des mati`eres

| I  | Aspect alg´ebrique                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                     | 9                                                                          |  |  |  |  |  |  |  |
|----|----------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------|----------------------------------------------------------------------------|--|--|--|--|--|--|--|
| 1  | Op´erateurs<br>1.1<br>Objets de base<br><br>1.2<br>Op´erateur de Mahler<br><br>1.2.1<br>Comportement des polynˆomes<br><br>1.2.2<br>Polynˆomes cyclotomiques<br><br>1.2.3<br>P´eriodicit´e dans les corps finis<br><br>1.3<br>Op´erateurs de section<br>                                                                                                                                                                                                                                                                                                                               |                                                                            |  |  |  |  |  |  |  |
| 2  | Arithm´etique euclidienne non commutative<br>23                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                        |                                                                            |  |  |  |  |  |  |  |
|    | 2.1<br>Forme normale<br><br>2.2<br>Division et pgcd<br><br>2.3<br>Ppcm<br><br>2.4<br>Factorisation<br><br>2.5<br>Interpolation<br>                                                                                                                                                                                                                                                                                                                                                                                                                                                     | 23<br>24<br>26<br>29<br>29                                                 |  |  |  |  |  |  |  |
|    |                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                        |                                                                            |  |  |  |  |  |  |  |
| 3  | ´<br>Equations de Mahler lin´eaires<br>3.1<br>Propri´et´es de clˆoture.<br><br>3.2<br>Solutions formelles<br><br>3.2.1<br>R´eduction au cas<br>c0<br>6= 0<br><br>3.2.2<br>R´eduction `a un syst`eme fini d'´equations<br><br>3.3<br>Aspect qualitatif et analytique<br><br>´<br>3.4<br>Etude dans les s´eries de Laurent<br><br>3.5<br>Solutions rationnelles<br><br>3.6<br>Solutions produits<br><br>3.6.1<br>Produit sous forme normale<br><br>3.6.2<br>Solution sous forme de produit<br><br>3.6.3<br>La m´ethode de r´eduction de Kuczma<br><br>3.6.4<br>Produits ´evanescents<br> | 31<br>32<br>35<br>35<br>39<br>47<br>50<br>51<br>55<br>55<br>58<br>60<br>61 |  |  |  |  |  |  |  |
| II | Aspect automatique                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                     | 65                                                                         |  |  |  |  |  |  |  |
| 4  | S´eries<br>B-r´eguli`eres<br>4.1<br>D´efinition<br><br>4.2<br>Repr´esentations lin´eaires<br><br>4.3<br>Matrices de Hankel<br>                                                                                                                                                                                                                                                                                                                                                                                                                                                         | 69<br>69<br>70<br>78                                                       |  |  |  |  |  |  |  |

#### TABLE DES MATIERES `

|     | 4.4 | R´ecurrences<br><br>83                                                       |
|-----|-----|------------------------------------------------------------------------------|
|     | 4.5 | Propri´et´es de clˆoture<br><br>88                                           |
|     | 4.6 | Coefficients des s´eries<br>B-r´eguli`eres<br><br>92                         |
|     | 4.7 | B-machines et s´eries<br>B-automatiques<br><br>98                            |
|     | 4.8 | Lemme de Fatou<br><br>101                                                    |
| 5   |     | R´ecurrences mahl´eriennes<br>105                                            |
|     | 5.1 | Equation minimale<br><br>105                                                 |
|     | 5.2 | Op´erateurs<br>B-rationnels<br><br>111                                       |
|     |     | 5.2.1<br>Alg`ebre des s´eries en<br>z<br>et<br>M<br><br>111                  |
|     |     | 5.2.2<br>Op´erateurs<br>B-rationnels<br><br>115                              |
|     |     | 5.2.3<br>Ecriture fractionnaire des op´erateurs<br>B-rationnels<br><br>119   |
|     | 5.3 | Extension aux anneaux<br><br>123                                             |
|     |     |                                                                              |
| 6   |     | Crit`eres de<br>B-r´egularit´e<br>125                                        |
|     | 6.1 | Crit`ere facile<br><br>127                                                   |
|     | 6.2 | Crit`ere g´en´eral<br><br>130                                                |
|     | 6.3 | Caract´eristique non nulle<br><br>132                                        |
|     |     | 6.3.1<br>Premier crit`ere pour les corps finis<br><br>134                    |
|     |     | 6.3.2<br>Deuxi`eme crit`ere pour les corps finis<br><br>134                  |
|     |     | Z/(p<br>a<br>6.3.3<br>Crit`ere pour les quotients<br>)<br><br>136            |
|     |     | 6= 0<br>6.3.4<br>Crit`ere pour un anneau de caract´eristique<br>m<br><br>137 |
|     |     | 6.3.5<br>Application aux partitions<br>B-aires<br><br>138                    |
|     | 6.4 | Corps alg´ebriquement clos<br><br>140                                        |
|     | 6.5 | Diff´erents types de r´ecurrence<br><br>142                                  |
|     |     |                                                                              |
| III |     | Aspect asymptotique<br>147                                                   |
| 7   |     | Asymptotique des suites mahl´eriennes<br>151                                 |
|     | 7.1 | Classification<br><br>151                                                    |
|     | 7.2 | S´eries<br>B-r´eguli`eres<br><br>154                                         |
|     |     | 7.2.1<br>Abscisse de convergence absolue<br><br>155                          |
|     |     | 7.2.2<br>Demi-r´eseaux<br><br>166                                            |
|     | 7.3 | Cas interne<br><br>168                                                       |
|     | 7.4 | Cas modulaire<br><br>170                                                     |
|     | 7.5 | Cas externe<br><br>172                                                       |
| 8   |     | Variations cyclotomiques<br>175                                              |
|     | 8.1 | Synopsis de la preuve<br><br>177                                             |
|     | 8.2 | Etude locale<br><br>179                                                      |
|     |     | 8.2.1<br>Transformation de Mellin<br><br>180                                 |
|     |     | Singularit´es de Λ∗<br>8.2.2<br><br>182                                      |
|     |     | ω<br>8.2.3<br>D´eveloppement en s´erie de Λω(t)<br><br>187                   |
|     |     | 8.2.4<br>D´eveloppement en s´erie de<br><br>191                              |
|     | 8.3 | Fω(t)<br>M´ethode de col<br><br>196                                          |
|     | 8.4 | Collecte<br><br>201                                                          |
|     |     |                                                                              |

# <span id="page-12-0"></span>Première partie Aspect algébrique

Les r´ecurrences avec retard ou ´equations aux diff´erences finies, comme la r´ecurrence qui d´efinit la suite de Fibonacci

$$F_n = F_{n-1} + F_{n-2},$$

sont bien connues en alg`ebre, en th´eorie des langages et en combinatoire [\[60,](#page-230-0) chap. 3][\[13,](#page-228-1) [21\]](#page-228-2). Par ailleurs les r´ecurrences diviser pour r´egner, comme la r´ecurrence

$$T_n = T_{\lfloor n/2 \rfloor} + T_{\lceil n/2 \rceil} + n - 1$$

qui donne le coˆut du tri-fusion dans le cas le pire, sont classiques en analyse d'algorithmes [\[36,](#page-229-1) [64\]](#page-230-1). Ces deux types de r´ecurrence entrent dans une classe qui les englobe. Les s´eries g´en´eratrices ordinaires f(z) des suites qu'elles d´efinissent sont dans les deux cas solutions d'´equations qui expriment une d´ependance lin´eaire `a coefficients polynomiaux entre f(z), f(z 2 ), f(z 4 ), etc. Plus g´en´eralement de telles ´equations en f(z), f(z <sup>B</sup>), f(z B<sup>2</sup> ), . . . sont dites mahl´eriennes en l'honneur de Kurt Mahler [\[50,](#page-230-2) [53,](#page-230-3) [51\]](#page-230-4), qui a ´etudi´e dans les ann´ees 26-30 la transcendance de certaines fonctions analytiques dans le cas lin´eaire et non lin´eaire et vers 1940 l'asymptotique de certaines suites en liaison avec des ´equations de cette forme.

La voie naturelle pour aborder des ´equations fonctionnelles lin´eaires consiste `a ´etudier d'abord les op´erateurs lin´eaires sous-jacents. Ici deux types de propri´et´es sont fondamentales : d'une part le comportement sur les polynˆomes de l'op´erateur de base, l'op´erateur de Mahler, qui fait passer de f(z) `a f(z <sup>B</sup>) ; d'autre part l'arithm´etique de ces op´erateurs. L'action de l'op´erateur de Mahler structure l'ensemble des polynˆomes irr´eductibles en forˆet et conf`ere un rˆole particulier aux polynˆomes cyclotomiques. L'alg`ebre des op´erateurs n'est pas commutative mais la relation de pseudo-commutativit´e Mz = z <sup>B</sup>M permet d'en normaliser l'´ecriture. De plus elle a la remarquable propri´et´e de poss´eder une division euclidienne `a gauche, ce qui permet de d´evelopper une arithm´etique ´el´ementaire, dans laquelle la lin´earit´e pallie le manque de commutativit´e. Cette arithm´etique montre qu'une s´erie mahl´erienne poss`ede une ´equation de Mahler minimale. Elle permet d'obtenir des propri´et´es de clˆoture : les s´eries mahl´eriennes forment une alg`ebre stable par d´erivation, qui contient les fractions rationnelles. Enfin elle ram`ene toute ´equation de Mahler `a une forme ´equivalente dans laquelle le coefficient de f(z) n'est pas nul.

La r´esolution des ´equations de Mahler peut ˆetre abord´ee de diff´erents points de vue. On peut vouloir obtenir des solutions formelles `a une pr´ecision fix´ee d'avance, par exemple `a z <sup>100</sup> pr`es. Le point crucial est que la r´ecurrence associ´ee `a l'´equation fonctionnelle se scinde en deux. Il y a d'abord une partie basse pour laquelle un petit syst`eme lin´eaire permet de d´eterminer la dimension de l'espace des solutions. Ensuite la partie haute qui par simple d´evidement fournit les termes successifs de la suite. L'obtention de la partie haute se fait par it´eration d'un op´erateur contractant et cela peut fournir de jolis d´eveloppements des solutions en s´eries de fractions rationnelles. Surtout ceci montre que les solutions formelles `a coefficients complexes d´efinissent des solutions m´eromorphes dans le disque unit´e. Dans l'espace des s´eries de Laurent, les r´esultats sont qualitativement les mˆemes car la valuation des solutions est minor´ee a priori. Enfin l'obtention de solutions sous forme close est un probl`eme naturel et important ; il est possible de d´eterminer les solutions rationnelles d'une ´equation de Mahler, voire certaines solutions qui s'´ecrivent sous forme d'un produit infini, ce qui fournit alors des facteurs du premier degr´e pour l'op´erateur associ´e.

## <span id="page-16-0"></span>Chapitre 1

## Op´erateurs

Ce chapitre a un statut pr´eparatoire. Les op´erateurs lin´eaires qui y sont ´etudi´es sont les outils alg´ebriques que nous utiliserons sans cesse. Il s'agit d'une part de l'op´erateur de Mahler, la substitution de z <sup>B</sup> `a z, et d'autre part des op´erateurs de section, qui trient les coefficients d'une s´erie suivant le r´esidu modulo B de leur indice.

Il est fondamental de d´eterminer leur action sur les polynˆomes et les fractions rationnelles car leur comportement sera la cl´e de nombreuses d´emonstrations. Ce chapitre est donc consacr´e `a tirer ces questions au clair, essentiellement dans deux cas : soit les coefficients sont pris dans le corps des rationnels, soit ils sont dans un corps fini. Dans le premier cas on met en valeur l'importance des polynˆomes cyclotomiques et dans le second on ´etudie des propri´et´es de p´eriodicit´e, ce qui est au fond la mˆeme id´ee. Dans ces deux situations on voit apparaˆıtre une structure arborescente qui permet de d´ecrire l'action de l'op´erateur de Mahler sur les polynˆomes irr´eductibles. Les r´esultats obtenus seront essentiellement utilis´es dans l'´etude des ´equations de Mahler au chapitre 3 et dans la recherche de crit`eres de B-r´egularit´e au chapitre 6.

#### <span id="page-16-1"></span>1.1 Objets de base

Dans tout le texte, la lettre B d´esigne un entier sup´erieur ou ´egal `a 2. Cette lettre B abr`ege la locution base de num´eration et ceci apparaitra clairement dans la seconde partie.

Les ˆetres math´ematiques que nous manipulerons le plus sont les s´eries formelles en une ind´etermin´ee z `a coefficients dans un anneau commutatif A,

$$f(z) = \sum_{n \ge 0} f_n \, z^n.$$

Elles forment une alg`ebre A[[z]] pour le produit de Cauchy ×, mais aussi pour le produit de Hadamard ,

$$f(z) \times g(z) = \sum_{n \ge 0} \sum_{k+l=n} f_k g_l z^n, \quad f(z) \odot g(z) = \sum_{n \ge 0} f_n g_n z^n.$$

La valuation de la s´erie f(z) est le premier entier ω(f) qui fournit un coefficient f<sup>n</sup> non nul, avec la convention ω(0) = +∞. Muni de l'ultram´etrique

$$(f,g) \longmapsto 2^{-\omega(f-g)}$$

A[[z]] est un espace complet [\[17\]](#page-228-3).

A l'occasion nous utiliserons aussi l'alg`ebre des s´eries de Laurent formelles ` A[[z]][1/z]. Dans le cas particulier o`u A est un corps K, il s'agit du corps des fractions K ((z)) de l'anneau int`egre K [[z]].

#### <span id="page-17-0"></span>1.2 Op´erateur de Mahler

A l'entier ` B est associ´e l'op´erateur de Mahler M<sup>B</sup> ou plus simplement M, d´efini par

$$Mf(z) = f(z^B).$$

Suivant les cas ce sera un op´erateur sur les polynˆomes, les fractions rationnelles, les s´eries formelles, les fonctions analytiques ou m´eromorphes. Il est lin´eaire et injectif pour tout ce qui concerne l'aspect formel.

L'alg`ebre lin´eaire et l'arithm´etique des polynˆomes sont les deux pierres angulaires des d´emonstrations dans ce travail et le comportement des polynˆomes par rapport `a cet op´erateur est un outil fondamental.

#### <span id="page-17-1"></span>1.2.1 Comportement des polynˆomes

Nous nous pla¸cons d'abord dans un corps alg´ebriquement clos K de caract´eristique nulle ou premi`ere avec B. Avec cette hypoth`ese l'arithm´etique des polynˆomes est ´equivalente `a la gestion de multi-ensembles de K, vus comme ensembles de racines des polynˆomes affect´ees de leur multiplicit´e et nous ´etudions donc les sous-ensembles du corps au regard de l'application z 7→ z B.

D´efinition 1. Un sous-ensemble de K est B-stable, s'il est stable par l'´el´evation `a la puissance B-i`eme.

La structure des applications d'un ensemble fini dans lui-mˆeme est bien connue [\[21,](#page-228-2) p. 84].

Proposition 1. Soit N un ensemble fini et φ une application de N dans lui-mˆeme. L'ensemble N est partitionn´e en un nombre fini de blocs B tels que la restriction de φ `a B a pour graphe fonctionnel un cycle sur lequel sont ´eventuellement enracin´es des arbres.

<span id="page-17-2"></span>D´efinition 2. Un α ∈ K est B-cyclique s'il appartient `a un cycle pour l'application z 7→ z B, c'est-`a-dire v´erifie

$$\alpha^{B^{\ell}} = \alpha.$$

Proposition 2. Un ´el´ement de K, qui est B-cyclique, est une racine de l'unit´e. Une racine de l'unit´e est B-cyclique si et seulement si son ordre est premier avec B.

Demonstration ´ . Supposons, en effet, que α est une racine de l'unit´e dont l'ordre est N (autrement dit, elle engendre le groupe des racines N-i`emes de l'unit´e).

Si N et B sont premiers entre eux, B est inversible modulo N et

$$B^{\phi(N)} \equiv 1 \bmod N$$
,

donc α appartient `a un cycle dont l'ordre divise φ(N).

Sinon, soit p un diviseur premier commun `a N et B. S'il existait un ` tel que

$$N \mid B^{\ell} - 1,$$

p diviserait 1, donc α n'est pas B-cyclique.

D´efinition 3. La distance de z ∈ K `a un cycle est la distance de z `a un cycle dans le graphe fonctionnel de z 7→ z <sup>B</sup>. C'est un ´el´ement de l'ensemble ordonn´e N ∪ {+∞}.

#### <span id="page-18-0"></span>1.2.2 Polynômes cyclotomiques

Dans la plupart des exemples que nous rencontrerons les polynômes sont à coefficients entiers. Parmi ceux-ci les polynômes cyclotomiques seront très utiles, car ils ont un comportement particulier au regard de l'opérateur de Mahler. Le corps de référence est donc ici le corps des rationnels.

<span id="page-18-1"></span>**Définition 4.** Nous notons  $\Omega_a$  l'ensemble des racines de l'unité dans le corps  $\mathbb{C}$  des nombres complexes dont l'ordre est a et  $\Phi_a(z) \in \mathbb{Z}[z]$  le polynôme cyclotomique d'indice a, avec  $\Phi_a(0) = 1$ .

Imposer  $\Phi_a(0) = 1$ , au lieu de la convention usuelle qui rend  $\Phi_a$  unitaire, ne concerne en réalité que  $\Phi_1(z) = 1 - z$ . Le fait d'avoir  $\Phi_a(0) = 1$  est plus adapté à l'usage que nous ferons des polynômes cyclotomiques. Comme on le sait [14, p. 363] [70, p. 551] les polynômes cyclotomiques sont irréductibles sur  $\mathbb{Q}$  et c'est pourquoi le corps de référence est ici  $\mathbb{Q}$ .

Rappelons que  $\Phi_a(z)$  est le polynôme minimal des racines primitives a-ième de l'unité (les éléments de  $\Omega_a$ ). Il est donné par

$$\Phi_a(z) = \prod_{\alpha \in \Omega_a} (1 - \alpha z)$$

ou encore

$$\Phi_a(z) = \prod_{d|a} \left(1 - z^{a/d}\right)^{\mu(d)}$$

en notant  $\mu$  la fonction de Möbius.

Les formules précédentes ne donnent pas un moyen de calcul efficace des polynômes cyclotomiques; il vaut mieux utiliser

$$\Phi_{pa}(z) = \frac{\Phi_a(z^p)}{\Phi_a(z)}$$

si p est un nombre premier qui ne divise pas a, et

$$\Phi_a(z) = \Phi_{\sqrt{a}} \left( z^{a/\sqrt{a}} \right)$$

si on note  $\sqrt{a}$  le radical de a, c'est-à-dire le nombre libre de carré  $p_1p_2\dots p_k$  pour  $a=p_1^{\alpha_1}p_2^{\alpha_2}\dots p_k^{\alpha_k}$ . En effet les racines de  $\Phi_{\sqrt{a}}(z)$  sont les racines de l'unité (primitives) d'ordre  $\sqrt{a}$ , donc celles de  $\Phi_{\sqrt{a}}(z^{a/\sqrt{a}})$  ont pour ordre, au sens de la théorie des groupes,  $\sqrt{a}\times a/\sqrt{a}=a$  et sont au nombre de  $\varphi(\sqrt{a})\times a/\sqrt{a}=\varphi(a)$ , d'où l'égalité.

EXEMPLE 1 : Ainsi, avec  $a = 600 = 2^3 \times 3 \times 5^2$ , les égalités

$$\Phi_{600}(z) = \Phi_{30}(z^{20}),$$

et

$$\Phi_{30}(z) = \Phi_{6\times 5}(z) = \frac{\Phi_{6}(z^{5})}{\Phi_{6}(z)} = \frac{1 - z^{5} + z^{10}}{1 - z + z^{2}} = 1 + z - z^{3} - z^{4} - z^{5} + z^{7} + z^{8},$$

donnent l'expression explicite

$$\Phi_{600}(z) = 1 + z^{20} - z^{60} - z^{80} - z^{100} + z^{140} + z^{160}$$

Les polynômes cyclotomiques ont des propriétés remarquables sous l'action de l'opérateur de Mahler, comme il apparaît dans la proposition suivante.

**Proposition 3.** Les seuls polynômes irréductibles,  $\phi(z)$ , de  $\mathbb{Q}[z]$  tels que  $\phi(z)$  divise  $\phi(z^B)$  et  $\phi(0) = 1$  sont les polynômes cyclotomiques  $\Phi_a(z)$  où a est premier avec B.

Demonstration ´ . Dire que φ(z) divise φ(z <sup>B</sup>) c'est dire que l'ensemble des racines de φ(z) est B-stable. En particulier il contient des racines primitives a-i`emes de l'unit´e pour un entier a premier avec B. Comme les Φa(z) sont irr´eductibles, φ(z) est n´ecessairement un Φa(z), o`u a est premier avec B.

Pour pr´eciser le comportement des polynˆomes cyclotomiques par rapport `a l'´el´evation `a la puissance B, nous introduisons une d´efinition.

D´efinition 5. Soient a et b deux entiers non nuls, dont les factorisations sont respectivement

$$a = p_1^{\alpha_1} \dots p_k^{\alpha_k} q_1^{\gamma_1} \dots q_m^{\gamma_m},$$

$$b = p_1^{\beta_1} \dots p_k^{\beta_k} r_1^{\delta_1} \dots r_n^{\delta_n},$$

les nombres premiers p1, . . . , pk, q1, . . . , qm, r1, . . . , r<sup>n</sup> ´etant distincts deux `a deux et les αi, βi, γi, δ<sup>i</sup> ´etant des entiers strictement positifs, alors

$$b' = r_1^{\delta_1} \dots r_n^{\delta_n}$$

est la partie de b ´etrang`ere `a a.

<span id="page-19-0"></span>Proposition 4. Si a et B sont deux entiers naturels non nuls, alors le polynˆome Φa(z <sup>B</sup>) se factorise en polynˆomes irr´eductibles de Q[z] sous la forme

$$\Phi_a(z^B) = \prod_{b|B'} \Phi_{aB/b}(z)$$

si B<sup>0</sup> d´esigne la partie de B ´etrang`ere `a a.

Demonstration ´ . Nous partons de deux formules connues. Si a et B sont premiers entre eux

$$\Phi_a(z^B) = \prod_{b|B} \Phi_{aB/b}(z).$$

Si p est premier et ne divise pas a

$$\Phi_{p^{\alpha}a}(z) = \Phi_{pa}(z^{p^{\alpha-1}}).$$

Exemple 2 : Avec a = 10 et B = 60, la partie de B ´etrang`ere `a a vaut B<sup>0</sup> = 3, d'o`u l'´egalit´e

$$\Phi_{10}(z^{60}) = \Phi_{200}(z)\Phi_{600}(z),$$

c'est-`a-dire

$$1 - z^{60} + z^{120} - z^{180} + z^{240} = (1 - z^{20} + z^{40} - z^{60} + z^{80})(1 + z^{20} - z^{60} - z^{80} - z^{100} + z^{140} + z^{160}).$$

L'´el´evation `a la puissance B induit sur l'ensemble des polynˆomes irr´eductibles φ(z) tels que φ(0) = 1 une relation qui `a chaque φ(z) associe les facteurs de φ(z <sup>B</sup>) et ceux-ci sont d'ailleurs tous distincts. La relation r´eciproque est une application qui `a un φ(z) associe le polynˆome (irr´eductible) dont les racines sont les puissances B-i`eme des racines de φ(z). Comme Bradford et Davenport [\[15\]](#page-228-5), nous pouvons dire que cette application est l'application graeffeB.

D´efinition 6. Si φ(z) est un polynˆome `a coefficients dans un corps commutatif, graeffeBφ(z) est le r´esultant de φ(y) et y <sup>B</sup> − z.

**Lemme 1.** Le coefficient dominant de graeffe<sub>B</sub> $\phi(z)$  est le coefficient dominant de  $\phi(z)$  élevé à la puissance B.

Si le polynôme  $\phi(z)$  est à coefficients entiers et primitif, il en est de même de graeffe<sub>B</sub> $\phi(z)$ .

DÉMONSTRATION. Il suffit d'ecrire, par exemple, le résultant comme un déterminant de Sylvester.

Pour le deuxième point, on raisonne par l'absurde en considérant le coefficient dominant modulo p, si p est un diviseur premier commun à tous les coefficients de graeffe<sub>B</sub> $\phi(z)$ .

Le fait d'utiliser le corps des rationnels permet de préciser les choses. Dans ce cas il y a, d'après les deux propositions précédentes, deux types de polynômes irréductibles au regard de l'application graeffe<sub>B</sub>: les cyclotomiques et les non cyclotomiques. Pour un polynôme non cyclotomique, ses images par les itérées de graeffe<sub>B</sub> sont toutes distinctes. Inversement ce polynôme est à la racine d'un arbre infini dont chaque noeud  $\phi(z)$  a pour fils les facteurs irréductibles de  $\phi(z^B)$ . Un polynôme cyclotomique  $\Phi_a$ , où a est premier avec B, est fixe par graeffe<sub>B</sub>. Les facteurs irréductibles de  $\Phi_a(z^B)$  sont les  $\Phi_{aB/b}(z)$  où b divise B,; en particulier  $\Phi_a(z)$  est lui-même un des facteurs de  $\Phi_a(z^B)$  et les autres sont des  $\Phi_{a'}$ , où a' n'est pas premier avec B. Pour les polynômes cyclotomiques  $\Phi_a$  où a n'est pas premier avec B le comportement est similaire à celui des polynômes non cyclotomiques, à la différence qu'en itérant un certaine nombre de fois graeffe<sub>B</sub> on trouve  $\Phi_{a'}$  où a' est la partie de a étrangère à B et que la suite des itérés par graeffe<sub>B</sub> est donc stationnaire.

Il sera commode d'employer une terminologie imagée.

**Définition 7.** Soient  $\phi$  et  $\psi$  deux polynômes irréductibles distincts à coefficients dans un corps  $\mathbb{K}$ , tels que  $\phi(0) = 1$  et  $\psi(0) = 1$ ; nous disons que  $\psi$  est fils de  $\phi$  si  $\psi$  est un facteur de  $\phi(z^B)$ , c'est-à-dire si  $\phi = \text{graeffe}_B \psi$ , et  $\psi$  est différent de  $\phi$ . Un descendant de  $\phi$  est un fils de  $\phi$  ou un descendant d'un fils de  $\phi$ .

**Théorème 1.** Le graphe de la relation « fils de » est une réunion d'arbres infinis. Si  $\mathbb{K} = \mathbb{Q}$ , les seuls éléments qui n'ont pas de père sont les polynômes cyclotomiques  $\Phi_a$  où a est premier avec B.

La comparaison de deux polynômes irréductibles  $\phi$  et  $\psi$  à coefficients rationnels tels que  $\phi(0) = 1$ et  $\psi(0) = 1$  peut se faire comme suit. On commence par chasser les dénominateurs et rendre les polynômes primitifs. Plusieurs cas se présentent alors. D'abord les résultats de Bradford et Davenport [15] permettent de déterminer s'il s'agit de polynômes cyclotomiques et si c'est le cas leurs indices (mais la procédure est plutôt coûteuse), ce qui permet de les comparer. Si l'un est cyclotomique mais l'autre ne l'est pas, ils ne sont pas comparables. Ensuite si les deux sont non cyclotomiques et si leurs racines ne sont pas toutes de module 1, la méthode de Graeffe par exemple fournit les modules maximum et minimum de leurs racines. Si l'un des quotients des logarithmes des deux modules maximum ou minimum n'est pas une puissance de B, ou si la puissance de B n'est pas la même, les deux polynômes ne sont pas comparables. Sinon, l'exposant obtenu donne la distance, d. possible d'un polynôme à l'autre dans le graphe de la relation « fils de » et il suffit de vérifier que l'un est bien l'image par graeffe $_{R}^{d}$  de l'autre. En pratique, la simple recherche des modules maximum et minimum par la méthode de Graeffe fait déjà voir la relation entre les deux polynômes. Enfin si les deux polynômes ont toutes leurs racines de module 1 sans être cyclotomiques, leurs coefficients dominants ne sont pas égaux à ±1, comme le montre le lemme qui suit, dû à Kronecker [57, p. 47]. Puisque le graeffe<sub>B</sub> d'un polynôme primitif est primitif, une égalité  $\psi(z) = \text{graeffe}_B^d \phi(z)$  impose la relation  $\psi_m = \phi_n^{B^d}$  entre les coefficients dominants respectifs de  $\psi$  et  $\phi$ . Ceci donne la valeur possible de d et il suffit de vérifier.

**Proposition 5.** Le fait que deux polynômes de  $\mathbb{Q}[z]$  soient liés par l'application graeffe<sub>B</sub> est algorithmiquement décidable.

**Lemme 2.** Soit f un polynôme unitaire irréductible de  $\mathbb{Z}[z]$  non constant dont toutes les racines sont de module inférieur ou égal à 1, alors ou bien f est un polynôme cyclotomique ou bien toutes les racines de f sont de module strictement inférieur à 1.

DÉMONSTRATION. Soient  $d \ge 1$  le degré de f et  $z_1, \ldots, z_d$  ses racines. Si f a comme racine une racine de l'unité, il est cyclotomique. Sinon supposons qu'il possède une racine de module 1, par exemple  $z_1$ . Pour tout n > 0, les  $z_i^n$  sont différents de 1 et l'entier  $\prod_{1 \le i \le d} (z_i^n - 1)$  n'est pas nul. Comme tous les  $z_i^n$  sont à une

distance de 1 plus petite que 2, l'inégalité

$$|z_1^n - 1| \ge \frac{1}{\prod_{1 \le i \le d} |z_i^n - 1|} \ge \frac{1}{2^{d-1}},$$

contredit le fait que l'ensemble des puissances de  $z_1$  est dense dans le cercle unité.

EXEMPLE 3 : Prenons  $\phi_1(z) = 1 + z^2 + z^3$  et  $\phi_2(z) = 1 + 6z + 21z^2 - z^3$ . Les racines, évaluées en flottants, sont respectivement

$$-1,465571232; 0,2327856159 + 0,7925519925i; 0,2327856159 - 0,7925519925i$$

et

$$21,28410791;-0,1420539549+0,1637195327i;-0,1420539549-0,1637195327i$$

d'où les modules maximum et minimum respectifs

$$R_1 = 1.465571232$$
;  $r_1 := 0.8260313576$ 

$$R_2 = 21,8410791; r_2 = 0,2167565720.$$

Comme

$$\frac{\ln R_2}{\ln R_1} = 7,99999999999999999999999999999999999$$

la seule possibilité est que

$$\phi_2 = \text{graeffe}_2^3 \phi_1$$

et il en est bien ainsi, car

$$\operatorname{graeffe}_2(1+z^2+z^3) = 1 + 2z + z^2 - z^3,$$
 
$$\operatorname{graeffe}_2(1+2z+z^2-z^3) = 1 - 2z + 5z^2 - z^3,$$
 
$$\operatorname{graeffe}_2(1-2z+5z^2-z^3) = 1 + 6z + 21z^2 - z^3.$$

#### <span id="page-21-0"></span>1.2.3 Périodicité dans les corps finis

Nous montrerons, dans le chapitre 6, que certaines fractions rationnelles à coefficients dans un corps fini vivent dans un espace vectoriel de dimension finie. Ceci équivaut à dire qu'elles admettent toutes une même période pour la suite des coefficients de leur développement en série formelle.

**Définition 8.** Soit g un polynôme à coefficients dans un anneau commutatif avec g(0) inversible. Nous disons que g est périodique si la suite des coefficients de la série formelle 1/g est périodique. Une (respectivement la) période de g est alors une (resp. la) période de cette suite.

Les deux propositions suivantes sont extraites du livre de Berlekamp [11].

Proposition. Soit g un polynˆome sur le corps Fq, de caract´eristique p, avec g(0) 6= 0. Si

$$g = \prod_{i} g_i^{m_i},$$

o`u les g<sup>i</sup> sont irr´eductibles de p´eriode Ti, la p´eriode de g est le ppcm des Ti, multipli´e par la premi`ere puissance de p sup´erieure ou ´egale `a tous les mi.

Proposition. Soit g un polynˆome irr´eductible de p´eriode T sur F<sup>q</sup> et n un nombre premier diff´erent de la caract´eristique p du corps.

Si n divise T, chaque facteur irr´eductible de f(z n ) a pour p´eriode nT.

Si n ne divise pas T, l'un des facteurs irr´eductibles de f(z n ) a pour p´eriode T et les autres ont pour p´eriode nT.

<span id="page-22-1"></span>Figure 1.1

Les relations de parent´e entre les facteurs irr´eductibles de g(z) = 1 +z <sup>2</sup> +z 3 , g(z 3 ) et g(z 9 ) dans le corps F2, montrent comment sont reli´ees leurs p´eriodes. Si h(z) a une p´eriode T multiple de 3, alors les facteurs de h(z 3 ) ont tous pour p´eriode 3 T ; par contre si T n'est pas divisible par 3, il y a exactement un facteur de h(z 3 ) qui a pour p´eriode T, alors que les autres ont pour p´eriode 3 T. Nous remarquons aussi que 9 est une puissance de 3 congrue `a une puissance de 2, la caract´eristique, modulo 7, la p´eriode, et c'est pourquoi g(z) est facteur de g(z 9 ).

Une lecture attentive de la d´emonstration montre que cette derni`ere proposition peut ˆetre pr´ecis´ee et g´en´eralis´ee.

<span id="page-22-2"></span><span id="page-22-0"></span>Corollaire 1. Dans chaque cas les facteurs irr´eductibles de g(z n ) sont distincts. De plus ils sont distincts de g(z) sauf si n ne divise pas T et n est congru `a une puissance de q modulo T et g(z) est alors le facteur de p´eriode T de g(z n ).

**Proposition 6.** Soit g un polynôme irréductible de période T sur  $\mathbb{F}_q$  et n un entier premier avec la caractéristique p du corps. Si n a pour décomposition en facteur premier

$$n = n_1^{\beta_1} \cdots n_I^{\beta_I} m_1^{\gamma_1} \cdots m_J^{\gamma_J},$$

les  $n_i$  divisant T et les  $m_j$  ne divisant pas T, les facteurs irréductibles de  $f(z^n)$  sont tous distincts et ont pour période les

 $n_1^{\beta_1}\cdots n_I^{\beta_I}m_1^{\delta_1}\cdots m_J^{\delta_J}T,$ 

avec  $0 \le \delta_j \le \gamma_j$  pour  $1 \le j \le J$ . De plus toutes ces périodes apparaissent effectivement, celles pour lesquelles un  $\delta_j$  est nul apparaissant exactement une fois.

DÉMONSTRATION. Par récurrence sur I et application répétée de la proposition précédente, le résultat est facilement atteint pour les entiers n dont les diviseurs premiers sont des diviseurs de T. De plus tous les polynômes irréductibles rencontrés sont différents. Ensuite une récurrence sur J, le cas précédent correspondant à J=0, fournit le résultat général. Si la proposition est établie pour l'entier  $\nu$ , soit m un nombre premier ne divisant ni T ni  $\nu$  et différent de p. La proposition précédente appliquée de façon répétée aux facteurs irréductibles de  $f(z^{\nu})$  fait apparaître les périodes  $\nu T$ ,  $\nu m T$ ,  $\cdots$ ,  $\nu m^{\gamma} T$  pour les facteurs de  $f(z^{\nu m^{\gamma}})$ . De plus tous les facteurs de  $f(z^{\nu m^{\gamma}})$  sont distincts. Si n n'est pas premier avec T (il existe des diviseurs premiers  $n_i$ ), les périodes des facteurs irréductibles de  $g(z^{n^{\ell}})$  sont de la forme

$$n_1^{\ell\beta_1}\cdots n_I^{\ell\beta_I}m_1^{\delta_1}\cdots m_I^{\delta_J}T,$$

avec  $0 \le \delta_j \le \ell \gamma_j$  pour  $1 \le j \le J$ , ce qui fait que les facteurs des  $g(z^{n^\ell})$ , pris dans leur ensemble, sont tous distincts. Par contre si n est premier avec T, les facteurs dont la période est de la forme

$$m_1^{\delta_1} \cdots m_J^{\delta_J} T$$

avec au moins un  $\delta_j$  nul ne sont pas nécessairement distincts.

Corollaire 2. Les facteurs irréductibles des polynômes g(z),  $g(z^n)$ ,  $\cdots$ ,  $g(z^{n^K})$  sont distincts sauf peut-être ceux de période

 $m_1^{\delta_1}\cdots m_I^{\delta_J}T$ ,

avec au moins un  $\delta_i$  nul, dans le cas où n est premier avec T.

Un petit raffinement du corollaire 1 permet de préciser comment g(z) apparaît dans les  $g(z^{n^k})$  si n est premier avec T et p.

<span id="page-23-0"></span>Corollaire 3. Supposons que n est premier avec la caractéristique p du corps  $\mathbb{F}_q$  et avec la période T de g(z). Alors g(z) est facteur de  $g(z^{n^k})$  si et seulement si  $n^k$  est congru à une puissance de q modulo T.

EXEMPLE 4 : Le polynôme à coefficients dans  $\mathbb{F}_2$ ,  $g=1+z^2+z^3$ , est irréductible de période 7. Avec n=3, qui est premier avec 7, le polynôme  $g(z^3)=1+z^6+z^9$ , se factorise en  $(1+z+z^3)(1+z+z^2+z^4+z^6)$ . Le premier facteur est de période 7, puisque la décomposition de  $1-z^7$  est

$$1 - z^7 = (1+z)(1+z+z^3)(1+z^2+z^3)$$

et le second est de période 21 car

$$\Phi_{21}(z) = \frac{(z^{21} - 1)(z - 1)}{(z^3 - 1)(z^7 - 1)} = (1 + z + z^2 + z^4 + z^6)(1 + z^2 + z^4 + z^5 + z^6).$$

Ensuite

$$g(z^9) = 1 + z^{18} + z^{27} = (1 + z^3 + z^9)(1 + z^3 + z^6 + z^{12} + z^{18})$$

et

$$1 + z^3 + z^9 = (1 + z^2 + z^3)(1 + z^2 + z^4 + z^5 + z^6),$$
  
$$1 + z^3 + z^6 + z^{12} + z^{18} = (1 + z + z^4 + z^5 + z^6)(1 + z + z^6)(1 + z^2 + z^3 + z^5 + z^6).$$

Ces derniers facteurs, sauf 1 + z <sup>2</sup> + z 3 , sont de p´eriode 63 d'apr`es la factorisation

$$\Phi_{63}(z) = (z^{63} - 1)(z^{3} - 1)/(z^{9} - 1)(z^{21} - 1) 
= (1 + z + z^{6})(1 + z^{5} + z^{6})(1 + z + z^{2} + z^{5} + z^{6}) 
\times (1 + z + z^{3} + z^{4} + z^{6})(1 + z + z^{4} + z^{5} + z^{6})(1 + z^{2} + z^{3} + z^{5} + z^{6}).$$

La premi`ere puissance de 3 congrue `a une puissance de 2 modulo 7 est 9 et nous ne sommes pas ´etonn´es de voir r´eapparaˆıtre g(z) comme facteur de g(z 9 ). Une bonne fa¸con de voir les choses (cf. figure [1.1\)](#page-22-1) est de consid´erer l'arbre dont la racine est ´etiquet´ee par g(z), dans lequel chaque nœud d'´etiquette h(z) a pour fils les nœuds ´etiquet´es par les facteurs irr´eductibles de h(z 3 ), ainsi que l'arbre obtenu en rempla¸cant chaque facteur par sa p´eriode.

#### <span id="page-24-0"></span>1.3 Op´erateurs de section

Parall`element `a l'op´erateur de Mahler, nous introduisons les op´erateurs de B-section, SB,r ou S<sup>r</sup> (0 ≤ r < B) d´efinis sur l'espace des s´eries de Laurent A[[z]][1/z], par

$$S_{B,r}f(z) = \sum_{n} f_{Bn+r}z^{n}.$$

Ils sont ´evidemment li´es `a l'op´erateur de Mahler puisque, pour toute f(z) ∈ A[[z]][1/z],

$$S_0 M f = f$$
,  $S_r M f = 0$   $(0 < r < B)$ .

Leur propri´et´e caract´eristique est

$$f(z) = \sum_{0 \le r < B} z^r S_{B,r} f(z^B)$$

pour toute f(z).

Si le corps de r´ef´erence est alg´ebriquement clos et si sa caract´eristique est nulle ou ne divise pas B, on peut aussi exprimer les op´erateurs de section par

$$S_r f(z^B) = \frac{1}{Bz^r} \sum_{0 \le j < B} \omega^{-rj} f(\omega^j z)$$

o`u ω est une racine primitive B-i`eme de l'unit´e.

Lemme 3. Les sections d'une fraction rationnelle `a coefficients dans un corps dont la caract´eristique est nulle ou ne divise pas B sont rationnelles. Les sections d'une fraction rationnelle g(z) ont alors pour pˆoles un sous-ensemble des puissances B-i`emes des pˆoles de g(z) et l'ordre d'un pˆole α de Srg(z) est major´e par l'ordre maximum des racines B-i`emes de α, qui sont pˆoles de g(z).

Demonstration ´ . Dans une extension convenable, la formule pr´ec´edente appliqu´ee `a

$$g(z) = \frac{1}{(z - \alpha)^k};$$

donne, en r´eduisant au mˆeme d´enominateur,

$$S_r g(z^B) = \frac{1}{Bz^r} \sum_{0 \le j < B} \omega^{-rj} \frac{1}{(\omega^j z - \alpha)^k} = \frac{\sum_{0 \le j < B} \omega^{-rj} \prod_{\ell \ne j} (\omega^\ell z - \alpha)^k}{(z^B - \alpha^B)^k}.$$

Le num´erateur et le d´enominateur de cette fraction sont premiers entre eux car les racines du d´enominateur annulent tous les termes de la somme qui figure au num´erateur sauf un. Il en r´esulte que le d´enominateur de la fraction Srg(z) est exactement (z − α B) k . Ainsi Srg(z) s'´ecrit

$$\frac{a_1}{z - \alpha^B} + \dots + \frac{a_k}{(z - \alpha^B)^k}$$

et, pour une fraction g ayant plusieurs pˆoles qui ont la mˆeme puissance B-i`eme, il faut additionner les diff´erentes contributions, d'o`u la majoration indiqu´ee sur l'ordre du pˆole.

A dire vrai il n'est pas indispensable d'utiliser un corps pour obtenir un r´esultat de cette nature. ` Supposons que A soit un anneau commutatif et notons E l'op´erateur de d´ecalage d´efini par

$$Ef(z) = \sum_{n} f_{n+1} z^{n}.$$

Dire qu'une s´erie formelle g(z) est une s´erie rationnelle c'est dire que toutes ses d´ecal´ees E<sup>k</sup> g(z) (k ≥ 0) demeurent dans un A-module de type fini G. C'est d'ailleurs ainsi que cette notion est d´efinie en th´eorie des langages formels. D'apr`es les ´egalit´es

$$ES_r = S_r E^B,$$

la s´erie Srg(z) vit dans le module de type fini, image par S<sup>r</sup> du module G, et est donc rationnelle. Cependant la notion de pˆole et a fortiori d'ordre d'un pˆole n'a plus de sens ici.

D´efinition 9. Si a et b sont deux entiers, b ´etant non nul, nous notons a ÷ b le quotient dans la division euclidienne de a par b.

<span id="page-25-0"></span>Lemme 4. Pour f, g ∈ A[[z]][1/z], les sections du produit de Cauchy fg s'´ecrivent

$$S_r(fg) = \sum_{s+t \equiv r \bmod B} z^{(s+t) \div B} S_s(f) S_t(g)$$

Demonstration ´ . L'´egalit´e

$$f(z) = \sum_{0 \le r < B} z^r S_r f(z^B)$$

caract´erise les images d'une s´erie formelle f(z) par les op´erateurs de B-section. La formule r´esulte donc du d´eveloppement du produit de deux s´eries formelles f(z) et g(z) en fonction de leurs sections,

$$f(z)g(z) = \sum_{0 \le s < B} z^s S_s f(z^B) \sum_{0 \le t < B} z^t S_t g(z^B)$$
$$= \sum_{0 \le r < B} z^r \sum_{s+t \equiv r \bmod B} z^{[(s+t) \div B]B} S_s f(z^B) S_t g(z^B).$$

Il convient de remarquer que l'exposant (s + t) ÷ B ne peut prendre que les valeurs 0 ou 1, et que le seul cas o`u tous les exposants sont nuls est celui o`u r = B − 1.

## <span id="page-26-0"></span>Chapitre 2

## Arithmétique euclidienne non commutative

Les opérateurs linéaires sur les séries formelles,

$$f(z) \longmapsto c_0(z)f(z) + c_1(z)f(z^B) + \dots + c_N(z)f(z^{B^N}),$$

forment une algèbre non commutative. Ils sont essentiellement combinaisons de l'opérateur de Mahler,  $M: f(z) \mapsto f(z^B)$ , et de la multiplication par z. Ceux-ci ne commutant pas mais la relation de pseudo-commutativité

$$Mz = z^B M$$
.

conduit à la forme normale  $c_0(z) + c_1(z) M + \cdots + c_N(z) M^N$ .

L'existence d'une division euclidienne, disons unilatérale, permet de développer sur ces opérateurs une arithmétique élémentaire. On obtient ainsi les propriétés usuelles pour le pgcd et le ppcm et des méthodes effectives de calcul. La non commutativité de cette algèbre d'opérateurs oblige à remplacer les arguments classiques par des méthodes d'algèbre linéaire. Cependant il n'y a pas de théorème raisonnable de factorisation.

#### <span id="page-26-1"></span>2.1 Forme normale

L'algèbre des séries de Laurent  $\mathbb{K}((z))$  à coefficients dans le corps commutatif  $\mathbb{K}$  est un espace vectoriel et les endomorphismes de cet espace forment une algèbre dans laquelle nous distinguons d'une part l'opérateur de Mahler, M, défini par

$$Mf(z) = f(z^B),$$

et d'autre part les opérateurs de multiplication  $\times_a$  par une fraction rationnelle donnée a(z):

$$\times_a f(z) = a(z)f(z).$$

Le passage de a(z) à  $\times_a$  est un homomorphisme d'algèbre de  $\mathbb{K}(z)$  dans  $\operatorname{End}_{\mathbb{K}}(\mathbb{K}((z)))$ , qui est injectif, et ceci permet d'identifier  $\mathbb{K}(z)$  à son image. La sous-algèbre de  $\operatorname{End}_{\mathbb{K}}(\mathbb{K}((z)))$  engendrée par les opérateurs de multiplication et M est donc  $\mathbb{K}(z)[M]$  et le point crucial est la relation de pseudo-commutativité

$$Mz = z^B M$$

#### CHAPITRE 2. ARITHMETIQUE EUCLIDIENNE NON COMMUTATIVE ´

Grˆace `a elle, tout ´el´ement de K(z)[M] s'´ecrit

$$\sum_{k=0}^{K} c_k(z) M^k$$

et cette ´ecriture est unique. En effet une relation de d´ependance lin´eaire, `a coefficients polynomiaux,

$$\sum_{k=0}^{K} c_k(z) M^k = 0,$$

appliqu´ee `a f(z) = z <sup>m</sup>+1, o`u m est le plus grand degr´e des ´eventuels c<sup>k</sup> non nuls, fournit la nullit´e des ck.

Proposition 7. Tout ´el´ement de K(z)[M] s'´ecrit d'une unique fa¸con sous la forme

$$\sum_{k=0}^{K} c_k(z) M^k,$$

les ck(z) ´etant des fractions rationnelles.

Bien que M ne soit pas une ind´etermin´ee, cette unicit´e permet de parler du degr´e d'un ´el´ement P(z, M) de K(z)[M].

D´efinition 10. Le degr´e par rapport `a M d'un op´erateur P = P k ck(z) M<sup>k</sup> est le plus grand indice k tel que c<sup>k</sup> soit non nul. Nous le noterons degMP, avec la convention degM0 = −∞.

Le degr´e a toutes les propri´et´es que l'on peut attendre de lui et donne en particulier la proposition suivante par un argument classique.

Proposition 8. L'alg`ebre K(z)[M] est sans diviseur de 0 et ses ´el´ements inversibles sont les fractions rationnelles non nulles.

#### <span id="page-27-0"></span>2.2 Division et pgcd

L'arithm´etique que nous allons d´evelopper s'appuie essentiellement sur le fait que l'alg`ebre K(z)[M] poss`ede une division euclidienne.

Proposition 9. Soient F et G deux ´el´ements de K(z)[M], G ´etant non nul, il existe un unique couple (Q, R) d'´el´ements de K(z)[M] v´erifiant

$$F = QG + R$$

avec

$$R = 0$$
 ou  $\deg_M R < \deg_M G$ .

Demonstration ´ . Ceci se d´emontre comme pour la division euclidienne des polynˆomes. Pr´ecis´ement, si F = fnM<sup>n</sup> + · · · + f<sup>0</sup> et G = gmM<sup>m</sup> + · · · + g<sup>0</sup> avec f<sup>n</sup> et g<sup>m</sup> non nuls et n ≥ m, le pas ´el´ementaire de l'algorithme consiste `a poser Q<sup>1</sup> = fn M<sup>n</sup>−<sup>m</sup>g<sup>m</sup> M<sup>n</sup>−<sup>m</sup> puis F<sup>1</sup> = F − Q1G.

$$\begin{array}{c|ccccccccccccccccccccccccccccccccccc$$

<span id="page-28-0"></span>Une division euclidienne dans  $\mathbb{Q}(z)[M]$  avec B=3.

EXEMPLE 5 : Prenons B=3,  $F=(1-z)+zM+(1-z+z^2)M^2+z^4M^3$  et G=1+(1+z)M. La division euclidienne (cf. figure 2.1) donne l'égalité

$$(1+z)(1+z^3)(1+z^9)\left[z^4M^3+(1+z)M^2+zM+1\right] = \\ \left[(1+z)(1+z^3)z^4M^2+(1+z)(1+z-z^4+z^9+z^{10})M+(-1+2z^4-z^9+z^{13})\right]\left[(1+z)M+1\right] \\ + \left[2+z+z^3-z^4+2z^9+z^{10}+z^{12}\right].$$

Exemple 6 : Si le quotient entier de  $\ell$  par k est q, la division de  $z^n M^\ell - 1$  par  $z^p M^k - 1$  a pour quotient

$$z^{n-pB^{\ell-k}}M^{\ell-k} + z^{n-pB^{\ell-k}-pB^{\ell-2k}}M^{\ell-2k} + \dots + z^{n-pB^{\ell-k}-\dots-pB^{\ell-qk}}M^{\ell-qk}$$

et comme reste

$$z^{n-pB^{\ell-k}-\cdots-pB^{\ell-qk}}M^{\ell-qk}-1.$$

En particulier  $z^p M^k - 1$  divise  $z^n M^\ell - 1$  si et seulement si k divise  $\ell$  et  $n = p \frac{B^\ell - 1}{B^k - 1}$ .

Comme dans le cas classique, le fait d'avoir un anneau euclidien amène immédiatement la principalité.

**Théorème 2.** Les idéaux à gauche de  $\mathbb{K}(z)[M]$  sont principaux.

**Définition 11.** Nous notons (P) l'idéal à gauche de  $\mathbb{K}(z)[M]$  engendré par un opérateur P, l'ensemble des AP avec  $A \in \mathbb{K}(z)[M]$ .

Cette notation ne créera pas d'ambiguïté car nous n'utiliserons jamais d'idéaux à droite.

Soient F et G deux éléments non nuls de  $\mathbb{K}(z)[M]$ , l'idéal (F) + (G) étant principal s'écrit (D). Ceci montre que la paire  $\{F,G\}$  possède des pgcd. Comme les éléments de  $\mathbb{K}(z)$  sont les inversibles de  $\mathbb{K}(z)[M]$ , on peut supposer que

$$D = \sum_{k=0}^{N} c_k(z) M^k$$

avec des  $c_k(z)$  qui sont des polynômes premiers entre eux dans leur ensemble. Ainsi D est déterminé à multiplication près d'un élément non nul de  $\mathbb{K}$ . Si le corps de référence est  $\mathbb{Q}$ , on peut même

se ramener à des polynômes à coefficients entiers premiers entre eux dans leur ensemble, ce qui détermine un pgcd à  $\pm 1$  près. L'algorithme d'Euclide permet de calculer un pgcd de deux éléments et de trouver une relation de Bézout, d'ailleurs minimale au sens des degrés. Cependant une relation de Bézout ne donne pas comme d'habitude une décomposition en somme directe du noyau d'un opérateur faute de commutativité.

Corollaire 4. Deux opérateurs de  $\mathbb{K}(z)[M]$  ont un pgcd, qui se calcule par l'algorithme d'Euclide.

#### <span id="page-29-0"></span>2.3 Ppcm

Le traitement du pgcd était immédiat mais la non commutativité complique un peu l'étude du ppcm et ce sont des arguments d'algèbre linéaire qui vont permettre d'obtenir les résultats classiques. Si F et G sont deux éléments non nuls de  $\mathbb{K}(z)[M]$ , l'idéal  $(F) \cap (G)$  est principal et s'écrit (P), ce qui prouve l'existence de ppcm.

Exemple 7 : Aucun des deux opérateurs

$$F = 1 - \sum_{0 \le r \le B} z^r M, \quad G = \sum_{0 \le r \le B} z^r M$$

ne divise l'autre et un éventuel ppcm est de degré au moins 2. L'égalité

$$\begin{split} \left[\sum_{0 < r < B} z^{rB} M\right] \left[1 - \sum_{0 \le r < B} z^r M\right] = \\ \left[z^{B-1} \frac{z^{B(B-1)} - 1}{z^{B-1} - 1} \frac{z - 1}{z^B - 1} - \sum_{0 \le r < B} z^{rB} M\right] \left[\sum_{0 < r < B} z^r M\right], \end{split}$$

montre qu'un ppcm est ce produit commun,

$$\sum_{0 < r < B} z^{rB} M - \sum_{0 < r < B} z^{rB} \sum_{0 \le r < B} z^{rB} M^2.$$

Il se pourrait très bien que le ppcm de deux éléments non nuls soit nul, car le produit ne nous fournit pas un évident multiple non nul comme il est d'usage.

**Lemme 5.** Soient F et G deux éléments non nuls de  $\mathbb{K}(z)[M]$ , alors leur ppcm est non nul et de degré plus petit que  $\deg_M F + \deg_M G$ .

DÉMONSTRATION. Notons, pour abréger,  $d_F = \deg_M F$  et  $d_G = \deg_M G$ . Pour d entier naturel, le  $\mathbb{K}(z)$ -espace vectoriel  $\mathbb{K}(z)[M]_d$  constitué des opérateurs

$$E(z,M) = \sum_{0 \le k \le d} e_k(z) M^k$$

de degré inférieur ou égal à d, est de dimension d+1. L'application

$$\begin{array}{ccc} \mathbb{K}(z)[M] & \longrightarrow & \mathbb{K}(z)[M] \\ U & \longmapsto & UF \end{array}$$

est  $\mathbb{K}(z)$ -linéaire. Elle envoie le sous-espace  $\mathbb{K}(z)[M]_{d_F}$  dans le sous-espace  $\mathbb{K}(z)[M]_{d_F+d_G}$  et elle est injective car il n'y a pas de diviseurs de 0 dans  $\mathbb{K}(z)[M]$ . Il en est de même pour l'application  $V\mapsto VG$  et l'image de  $\mathbb{K}(z)[M]_{d_G}$  par celle-ci. Comme la somme des dimensions des deux images dépasse strictement la dimension de  $\mathbb{K}(z)[M]_{d_E+d_G}$ , leur intersection n'est pas réduite à  $\{0\}$ .

**Proposition 10.** Si F et G sont deux éléments non nuls de  $\mathbb{K}(z)[M]$ , un ppcm, P, et un pgcd, D. de F et G vérifient

$$\deg_M P + \deg_M D = \deg_M F + \deg_M G.$$

DÉMONSTRATION. On peut supposer que D=1, car  $\operatorname{ppcm}(\tilde{F}D,\tilde{G}D)=\operatorname{ppcm}(\tilde{F},\tilde{G})D$ . Nous notons P=XF=YG le ppcm de F et G puis  $\mathcal E$  l'espace des opérateurs de degré strictement plus petit que celui de P et enfin  $\mathcal F=(F)\cap\mathcal E$  et  $\mathcal G=(G)\cap\mathcal E$ . Le caractère minimal de P montre que  $\mathcal F\cap\mathcal G=\{0\}$ . Ensuite le fait que F et G sont premiers entre eux permet d'écrire une relation de Bézout

$$UF + VG = 1.$$

Si C est un élément de  $\mathcal{E}$ , cette égalité donne successivement

$$C = CUF + CVG$$
,

puis en divisant CU par X,  $CU = U_0 + SX$  avec  $\deg U_0 < \deg X$  ou  $U_0 = 0$ , et enfin

$$C = U_0 F + V_0 G,$$

avec  $V_0 = CV + SY$ . La considération des degrés montre que  $\deg V_0 < \deg Y$ . Ainsi  $\mathcal{E} = \mathcal{F} + \mathcal{G}$ . Il est clair que  $\dim \mathcal{F} = \deg X$  et  $\dim \mathcal{G} = \deg Y$  et l'égalité  $\mathcal{E} = \mathcal{F} \bigoplus \mathcal{G}$  fournit

$$\deg P = \deg X + \deg Y.$$

Cependant

$$\deg P = \deg X + \deg F = \deg Y + \deg G$$

d'où la conclusion attendue,

$$\deg P = \deg F + \deg G.$$

Après ce résultat théorique, venons en à une question pratique. Le calcul du ppcm ne peut se faire par la formule classique P = FG/D, qui n'est plus valable ici. On peut montrer qu'un ppcm de F et G, en supposant que F et G ont d'abord été ramenés dans  $\mathbb{K}[z, M]$ , est de la forme

$$P = \sum_{\substack{0 \le j \le \mu \\ 0 \le k \le d_F + d_G}} P_{j,k} z^j M^k,$$

en notant  $m_F$  et  $m_G$  les degrés de F et G comme polynômes en z et

$$\mu = (d_F + 1)B^{d_F}m_G + (d_G + 1)B^{d_G}m_F.$$

On peut donc chercher un ppcm de F et G en employant une méthode de coefficients indéterminés, mais ceci ne se ferait pas sans mal car l'équation xy = u a une infinité de solutions (x, y) dans les fractions rationnelles. Nous préférons employer la méthode assez brutale suivante. D'abord on peut supposer que F et G sont à coefficients polynomiaux et premiers entre eux et nous notons toujours  $d_F = \deg_M F$  et  $d_G = \deg_M G$  puis  $N = d_F + d_G$ . D'après la proposition précédente les deux opérateurs ont un ppcm, P, dans les opérateurs de degré N. Cela suppose que

$$P = UF = VG$$

avec

$$U = \sum_{k} u_k(z) M^k, \quad V = \sum_{\ell} v_{\ell}(z) M^{\ell},$$

#### CHAPITRE 2. ARITHMÉTIQUE EUCLIDIENNE NON COMMUTATIVE

U et V étant de degré  $N-d_F$  et  $N-d_G$ . Pour déterminer ces N+2 inconnues que sont les polynômes  $u_k$  et  $v_\ell$ , nous écrivons que UF et VG coïncident sur  $1, z, ..., z^{N+1}$ , id est

$$\sum_{k=0}^{N-d_F} u_k(z) M^k F z^j = \sum_{\ell=0}^{N-d_G} u_\ell(z) M^\ell G z^j, \quad \text{pour } 0 \le j \le N+1.$$

D'après la proposition précédente, la matrice carrée,  $C_N$ , de ce système linéaire a pour noyau une droite.

EXEMPLE 8 : Avec B=2, les deux opérateurs  $F=zM^2$ , G=z-M sont premiers entre eux. Ici N=3 et la matrice du système est

$$C_{3} = \begin{bmatrix} z & z^{2} & z - 1 & z^{2} - 1 & z^{4} - 1 \\ z^{5} & z^{10} & 0 & 0 & 0 \\ z^{9} & z^{18} & z^{3} - z^{4} & z^{6} - z^{8} & z^{12} - z^{16} \\ z^{13} & z^{26} & z^{4} - z^{6} & z^{8} - z^{12} & z^{16} - z^{24} \\ z^{17} & z^{34} & z^{5} - z^{8} & z^{10} - z^{16} & z^{20} - z^{32} \end{bmatrix}$$

Elle a un noyau de dimension 1, engendré par le vecteur

$$(u_0 \quad u_1 \quad -v_0 \quad -v_1 \quad -v_2) = (z^5 \quad -1 \quad 0 \quad 0 \quad -z^2).$$

Il lui correspond les deux opérateurs

$$U = z^5 - M, \quad V = z^2 M^2,$$

et le ppcm cherché,

$$(z^5 - M)(zM^2) = z^2M^2(z - M) = z^6M^2 - z^2M^3.$$

Un ppcm de  $zM^2$  et z-M est donc  $z^4M^2-M^3$ .

Si l'on cherche, par curiosité, des solutions dans l'espace des opérateurs de degré inférieur ou égal à 4, on utilise la matrice

$$C_4 = \begin{bmatrix} z & z^2 & z^4 & z-1 & z^2-1 & z^4-1 & z^8-1 \\ z^5 & z^{10} & z^{20} & 0 & 0 & 0 & 0 \\ z^9 & z^{18} & z^{36} & z^3-z^4 & z^6-z^8 & z^{12}-z^{16} & z^{24}-z^{32} \\ z^{13} & z^{26} & z^{52} & z^4-z^6 & z^8-z^{12} & z^{16}-z^{24} & z^{32}-z^{48} \\ z^{17} & z^{34} & z^{68} & z^5-z^8 & z^{10}-z^{16} & z^{20}-z^{32} & z^{40}-z^{64} \\ z^{21} & z^{42} & z^{84} & z^6-z^{10} & z^{12}-z^{20} & z^{24}-z^{40} & z^{48}-z^{80} \\ z^{25} & z^{50} & z^{100} & z^7-z^{12} & z^{14}-z^{24} & z^{28}-z^{48} & z^{56}-z^{96} \end{bmatrix}$$

et le noyau de  $C_4$  admet pour base les 2 vecteurs

$$(u_0 \quad u_1 \quad u_2 \quad -v_0 \quad -v_1 \quad -v_2 \quad -v_3) = (z^5 \quad -1 \quad 0 \quad 0 \quad 0 \quad -z^2 \quad 0),$$

qui donne à nouveau

$$U = z^5 - M$$
,  $V = z^2 M^2$ .

mais aussi le vecteur

$$( \ u_0' \quad u_1' \quad u_2' \quad -v_0' \quad -v_1' \quad -v_2' \quad -v_3' \ ) = ( \ z^{15} \quad 0 \quad -1 \quad 0 \quad 0 \quad -z^{12} \quad -z^4 \ ),$$

qui fournit

$$U' = z^{15} - M^2$$
,  $V' = z^{12}M^2 + z^4M^3$ 

et un multiple commun

$$(z^{15} - M^2)zM^2 = (z^{12}M^2 + z^4M^3)(z - M) = z^{16}M^2 - z^4M^4$$

Celui-ci est bien un multiple du ppcm :

$$z^{16}M^2 - z^4M^4 = z^4(z^8 + M)(z^4M^2 - M^3).$$

Il est possible de d´efinir la notion de valuation comme nous avons d´efinie celle de degr´e et nous laissons au lecteur le soin de prouver le r´esultat suivant.

Proposition 11. Si F et G sont deux ´el´ements non nuls de K(z)[M], un ppcm de F et G a pour valuation le maximum des valuations de F et G.

#### <span id="page-32-0"></span>2.4 Factorisation

Malgr´e quelques d´efauts, les r´esultats obtenus jusqu'ici sont tr`es similaires `a ceux de l'arithm´etique ´el´ementaire. Cependant il ne peut y avoir de th´eor`eme de factorisation raisonnable. En effet les factorisations en produit A` · · · A<sup>1</sup> ne correspondent pas `a l'arithm´etique que nous avons d´evelopp´e et les d´ecompositions de la forme ppcm(A1, . . . , A`) n'existent g´en´eralement pas.

Exemple 9 : Avec B = 2, les seules ´ecritures de

$$A = (1 - zM)z^2M = z^2M - z^5M$$

sous forme de produit sont

$$A = \left[c(z) - zc(z^2)M\right] \frac{z^2}{c(z)}M,$$

o`u c(z) est une fraction rationnelle non nulle. Les op´erateurs M, z <sup>2</sup>M et z <sup>2</sup>/c(z)M sont associ´es, mais pas 1 − zM et c(z) − zc(z 2 )M, `a moins que c(z) = c(z 2 ), ce qui signifie que c est dans le corps de base. De plus A n'est pas ppcm de 1 − zM et z <sup>2</sup>M, puisqu'un ppcm est M − z <sup>2</sup>M. Une factorisation de A en accord avec les notions d´efinies plus haut devrait fournir un ´egalit´e de la forme

$$(A) = (P) \cap (Q).$$

En effet, A n'est pas irr´eductible puisqu'il est divisible par M. Il ne peut pas avoir plus de deux facteurs puisqu'il est de degr´e 2. H´elas, le seul facteur disponible est M et nous ne pouvons obtenir une ´egalit´e entre id´eaux qui exprime que A est r´eductible.

Les seules factorisations possibles consistent en des produits au sens usuel, mais ceci n'est pas compatible avec l'arithm´etique d´efinie plus haut : un produit de facteurs premiers entre eux n'est pas un ppcm des facteurs.

#### <span id="page-32-1"></span>2.5 Interpolation

La d´etermination de l'id´eal annulateur du sous-espace des polynˆomes de degr´e inf´erieur ou ´egal `a n permet de rendre homog`enes les ´equations de Mahler `a second membre polynomial.

Proposition 12. Il existe un unique op´erateur A ∈ K(z)[M] de degr´e inf´erieur ou ´egal `a n, qui prend des valeurs donn´ees b0, b1, . . . , b<sup>n</sup> ∈ K(z) sur 1, z, . . . , z<sup>n</sup> .

Demonstration ´ . L'op´erateur cherch´e est de la forme

$$A = \sum_{k=0}^{n} a_k M^k,$$

et l'interpolation se traduit par le syst`eme

$$\sum_{k=0}^{n} a_k(z) z^{B^k j} = b_j(z), \quad j = 0, \dots, n$$

#### CHAPITRE 2. ARITHMÉTIQUE EUCLIDIENNE NON COMMUTATIVE

dont la matrice est

$$D_n = \left(z^{B^k j}\right)_{0 \le j, k \le n}.$$

C'est une matrice de Vandermonde et son déterminant est

$$\Delta_n = \prod_{0 \le k < \ell \le n} \left( z^{B^{\ell}} - z^{B^k} \right) \ne 0,$$

d'où la proposition.

Corollaire 5. Notons, pour k et n entiers naturels,

$$A_k = z^{(B-1)k} - M$$

et

$$P_n = \operatorname{ppcm}(A_0, \cdots, A_n).$$

Alors  $P_n$  est un opérateur de degré n+1 donné par

$$P_n = M^{n+1} - \sum_{k=0}^{n} \prod_{\ell \neq k} \frac{z^{B^{n+1}} - z^{B^{\ell}}}{z^{B^k} - z^{B^{\ell}}} M^k.$$

DÉMONSTRATION. La démonstration précédente, appliquée au système dans lequel les seconds membres sont les  $M^{n+1}z^j$ , permet de calculer  $P_n$ .

**Proposition 13.** Un opérateur  $A \in \mathbb{K}(z)[M]$ , qui s'annule sur  $\mathbb{K}[z]_n$ , est un multiple de  $P_n$ .

DÉMONSTRATION. L'opérateur  $A_k$  engendre l'annulateur de  $z^k$ , donc l'annulateur de  $\mathbb{K}[z]_n$  est engendré par le ppcm des  $A_k$ ,  $0 \le k \le n$ .

## <span id="page-34-0"></span>Chapitre 3

#### Equations de Mahler lin´eaires ´

Les ´equations fonctionnelles de la forme

$$c_0(z)f(z) + c_1(z)f(z^B) + \dots + c_N(z)f(z^{B^N}) = b(z)$$

sont les ´equations de Mahler lin´eaires. Il existe de nombreux exemples de telles ´equations et mˆeme d'´equations plus g´en´erales li´ees aux questions de transcendance [\[39,](#page-229-2) [46\]](#page-229-3), mais ces ´equations sont tr`es rarement ´etudi´ees en elles-mˆeme. On trouve dans le travail de Kuczma [\[47,](#page-229-4) [48\]](#page-230-7) des indications assez pr´ecises pour le cas N = 1, mais relativement superficielles d`es que N ≥ 2.

Les s´eries solutions de ces ´equations sont les s´eries mahl´eriennes. Elles forment une alg`ebre close par les lois usuelles et par d´erivation, tout comme les s´eries holonomes de Stanley, Lipshitz et Zeilberger [\[65,](#page-230-8) [49,](#page-230-9) [72\]](#page-230-10), et constituent le cadre de cette th`ese.

Les r´esultats d'arithm´etique permettent de supposer que l'´equation a un coefficient c0(z) non nul sans introduire de solutions parasites et mˆeme fournissent un moyen effectif de calculer une telle ´equation ´equivalente. On peut aussi imposer que le second membre b(z) soit nul si l'´equation propos´ee a un second membre mahl´erien. Cependant ceci n'est gu`ere utile en pratique car on pr´ef`ere diminuer l'ordre de l'´equation, quitte `a augmenter la taille du second membre.

Pour ce qui est des s´eries formelles, la r´esolution num´erique se fait en deux temps : d'abord par un syst`eme lin´eaire fini, qui d´etermine la dimension de l'espace des solutions, puis par it´eration, et ceci permet de montrer que les s´eries enti`eres obtenues ont un rayon de convergence non nul. Le traitement s'´etend d'ailleurs aux ´equations,

$$c_0(z)f(\phi_0(z)) + c_1(z)f(\phi_1(z)) + \cdots + c_N(z)f(\phi_N(z)) = b(z),$$

baptis´ees ici ´equations de Mahler lin´eaires g´en´erales, et fournit des r´esultats qualitativement similaires. Dans celles-ci les φk(z) sont des s´eries formelles, ou des fonctions analytiques au voisinage de 0, de valuation sup´erieure ou ´egale `a 2, sauf φ0(z) qui est r´eversible.

La recherche des solutions sous forme close, en particulier de solutions rationnelles ou sous forme de produits infinis, est une question naturelle qui permet de donner de jolies formules comme

$$1 = \sum_{k \ge 0} \frac{(-1)^k z^{2^k - 1} \left( 1 - z^{2^k} \right) \left( 1 + 2z^{2^k} \right)}{(1 - 2z^2)(1 - 2z^4) \cdots (1 - 2z^{2^{k+1}})},$$

$$1 - (1 - z) \prod_{k \ge 0} \left( 1 - z^{2^k} \right) = 2 \sum_{k \ge 0} \left[ z^{2^k} \prod_{k \ge j} \left( 1 - z^{2^j} \right) \right].$$

#### CHAPITRE 3. EQUATIONS DE MAHLER LIN ´ EAIRES ´

Elle am`ene `a d´eterminer les produits infinis mahl´eriens qui se r´eduisent `a des fractions rationnelles commme

$$\prod_{k\geq 0} \frac{1}{p(z^{10^k})} = 1 + z + z^2,$$

$$^7 + z^9 - z^{11} + z^{12} - z^{14} + z^{15} - z^{17} + z^{11} + z^{11} + z^{11} + z^{11} + z^{11} + z^{11} + z^{11} + z^{11} + z^{11} + z^{11} + z^{11} + z^{11} + z^{11} + z^{11} + z^{11} + z^{11} + z^{11} + z^{11} + z^{11} + z^{11} + z^{11} + z^{11} + z^{11} + z^{11} + z^{11} + z^{11} + z^{11} + z^{11} + z^{11} + z^{11} + z^{11} + z^{11} + z^{11} + z^{11} + z^{11} + z^{11} + z^{11} + z^{11} + z^{11} + z^{11} + z^{11} + z^{11} + z^{11} + z^{11} + z^{11} + z^{11} + z^{11} + z^{11} + z^{11} + z^{11} + z^{11} + z^{11} + z^{11} + z^{11} + z^{11} + z^{11} + z^{11} + z^{11} + z^{11} + z^{11} + z^{11} + z^{11} + z^{11} + z^{11} + z^{11} + z^{11} + z^{11} + z^{11} + z^{11} + z^{11} + z^{11} + z^{11} + z^{11} + z^{11} + z^{11} + z^{11} + z^{11} + z^{11} + z^{11} + z^{11} + z^{11} + z^{11} + z^{11} + z^{11} + z^{11} + z^{11} + z^{11} + z^{11} + z^{11} + z^{11} + z^{11} + z^{11} + z^{11} + z^{11} + z^{11} + z^{11} + z^{11} + z^{11} + z^{11} + z^{11} + z^{11} + z^{11} + z^{11} + z^{11} + z^{11} + z^{11} + z^{11} + z^{11} + z^{11} + z^{11} + z^{11} + z^{11} + z^{11} + z^{11} + z^{11} + z^{11} + z^{11} + z^{11} + z^{11} + z^{11} + z^{11} + z^{11} + z^{11} + z^{11} + z^{11} + z^{11} + z^{11} + z^{11} + z^{11} + z^{11} + z^{11} + z^{11} + z^{11} + z^{11} + z^{11} + z^{11} + z^{11} + z^{11} + z^{11} + z^{11} + z^{11} + z^{11} + z^{11} + z^{11} + z^{11} + z^{11} + z^{11} + z^{11} + z^{11} + z^{11} + z^{11} + z^{11} + z^{11} + z^{11} + z^{11} + z^{11} + z^{11} + z^{11} + z^{11} + z^{11} + z^{11} + z^{11} + z^{11} + z^{11} + z^{11} + z^{11} + z^{11} + z^{11} + z^{11} + z^{11} + z^{11} + z^{11} + z^{11} + z^{11} + z^{11} + z^{11} + z^{11} + z^{11} + z^{11} + z^{11} + z^{11} + z^{11} + z^{11} + z^{11} + z^{11} + z^{11} + z^{11} + z^{11} + z^{11} + z^{11} + z^{11} + z^{11} + z^{11} + z^{11} + z^{11} + z^{11} + z^{11} + z^{11} + z^{11} + z^{11} + z^{11} + z^{11} + z^{11} + z^{11} + z^{11} + z^{11} + z^{11} + z^{11} + z^{11} + z^{11} + z^{11} + z^{11} + z^{11} + z^{11} + z^{11} + z^{11} +$$

18 .

#### <span id="page-35-0"></span>3.1 Propri´et´es de clˆoture.

<sup>3</sup> − z

<sup>4</sup> + z

<sup>6</sup> − z

si p(z) = 1 − z + z

Toutes les s´eries utilis´ees ici sont des s´eries formelles `a coefficients dans un corps commutatif K.

D´efinition 12. Une s´erie de Laurent f(z) = X +∞ n=n<sup>0</sup> fnz n , n<sup>0</sup> ∈ Z, est B-mahl´erienne si elle satisfait une ´equation de Mahler homog`ene

$$c_0(z)f(z) + c_1(z)f(z^B) + \dots + c_N(z)f(z^{B^N}) = 0$$

`a coefficients des fractions rationnelles c0, . . . , c<sup>N</sup> non toutes nulles.

Evidemment on peut supposer que les ck(z) sont des polynˆomes mais la d´efinition pr´ec´edente met l'accent sur le fait que f(z), f(z <sup>B</sup>), . . . , f(z B<sup>N</sup> ) forment une famille li´ee dans le K(z)-espace vectoriel K((z)). Ceci est `a rapprocher de l'´etude des s´eries D-finies ou holonomes, dont les d´eriv´ees successives engendrent un espace de dimension finie sur les fractions rationelles.

Le fait que K [z, M] soit principal `a gauche implique tout de suite l'existence d'une ´equation minimale pour une s´erie mahl´erienne, dont l'ordre fournit la dimension de l'espace engendr´e par les f(z B<sup>k</sup> ) sur K(z). En effet les op´erateurs qui s'annulent sur une s´erie mahl´erienne f(z) forment un id´eal `a gauche, qui est principal et est engendr´e par un op´erateur P. L'´equation P(z, M)h(z) = 0 est une ´equation minimale de f(z) et le quotient K(z) [M]/(P) est isomorphe, comme K(z)-espace vectoriel, `a K(z) [M]<d, l'espace des op´erateurs de degr´e strictement inf´erieur `a d = deg P, et `a l'espace engendr´e par les f(z B<sup>k</sup> ) dans K((z)).

D´efinition 13. Une ´equation minimale d'une s´erie mahl´erienne f(z) est un g´en´erateur de l'id´eal `a gauche des op´erateurs de K [z, M] qui s'annulent sur f(z).

Il sera commode d'employer la convention suivante pour ´eviter des formulations par cas.

D´efinition 14. Une suite (fn) `a valeurs dans un anneau est ´etendue des entiers aux rationnels par la valeur 0,

$$f_x = \begin{cases} f_n & si \ x = n \in \mathbb{N}, \\ 0 & sinon. \end{cases}$$

En particulier (fn/B) est la suite qui vaut f<sup>k</sup> si n = kB est multiple de B et 0 sinon.

Au lieu d'exprimer la d´efinition d'une s´erie mahl´erienne sur la s´erie formelle, on peut l'´enoncer en termes de r´ecurrence sur ses coefficients. Or les deux op´erateurs de base sur les s´eries, la multiplication par z et la substitution par z B,

$$f(z) \longmapsto z f(z), \quad f(z) \longmapsto f(z^B),$$

se traduisent imm´ediatement dans l'espace des suites par l'op´erateur de d´ecalage et l'op´erateur d'homoth´etie sur les indices,

$$(f_n) \longmapsto (f_{n-1}), \quad (f_n) \longmapsto (f_{n/B}).$$

D´efinition 15. Une suite (fn) est B-mahl´erienne si elle satisfait une relation de r´ecurrence

$$\sum_{\ell} c_{0,\ell} f_{n-\ell} + \sum_{\ell} c_{1,\ell} f_{(n-\ell)/B} + \dots + \sum_{\ell} c_{N,\ell} f_{(n-\ell)/B^N} = 0$$

avec les scalaires ck,` non tous nuls, c'est-`a-dire si sa s´erie g´en´eratrice est mahl´erienne.

Th´eor`eme 3. L'espace des s´eries B-mahl´eriennes poss`ede les propri´et´es de stabilit´e suivantes :

- 1. les fractions rationnelles sont mahl´eriennes ;
- 2. si f(z) ∈ K((z)) satisfait une ´equation de Mahler

$$c_0(z)f(z) + c_1(z)f(z^B) + \ldots + c_N(z)f(z^{B^N}) = b(z),$$

dont le second membre b(z) est une s´erie mahl´erienne, alors f(z) est une s´erie mahl´erienne ;

- 3. si f(z) est mahl´erienne, il en est de mˆeme de f(z <sup>B</sup>);
- 4. les s´eries mahl´eriennes forment un sous-espace vectoriel du K-espace vectoriel K((z)) et mˆeme du K(z)-espace vectoriel K((z));
- 5. si f et g sont deux s´eries mahl´eriennes, il en est de mˆeme de leur produit de Cauchy f × g ;
- 6. si f est une s´erie mahl´erienne, sa s´erie d´eriv´ee f 0 est aussi mahl´erienne.

Demonstration ´ . Le premier, le deuxi`eme et le troisi`eme points sont ´evidents. Pour le premier, il suffit d'´ecrire

$$r(z) = \frac{r(z)}{r(z^B)} r(z^B).$$

Pour le second, on multiplie `a gauche l'´equation avec second membre par un op´erateur qui annule b(z) et pour le troisi`eme on multiplie `a gauche l'´equation par M.

Pour le quatri`eme, il suffit de remarquer que le ppcm de deux op´erateurs qui s'annulent respectivement sur deux s´eries mahl´eriennes s'annule sur leur somme.

En ce qui concerne le produit de Cauchy, on ´ecrit les ´equations v´erifi´ees par f(z) et g(z) sous la forme

$$f(z^{B^K}) = \sum_{k=0}^{K-1} a_k(z) f(z^{B^k}), \quad g(z^{B^L}) = \sum_{k=0}^{L-1} b_k(z) f(z^{B^k})$$

et on constate ainsi que tous les produits f(z B<sup>k</sup> )g(z B` ), k ≥ 0, ` ≥ 0, vivent dans le sous-espace engendr´e par les f(z B<sup>k</sup> )g(z B` ) avec 0 ≤ k < K, 0 ≤ ` < L. Comme celui-ci est de dimension au plus KL, le produit fg v´erifie une ´equation d'ordre au plus KL.

Enfin si f est solution de

$$c_0(z)f(z) + c_1(z)f(z^B) + \ldots + c_N(z)f(z^{B^N}) = 0,$$

alors sa d´eriv´ee f <sup>0</sup> v´erifie

$$c_0(z)f'(z) + Bz^{B-1}c_1(z)f'(z^B) + \dots + B^N z^{B^N-1}c_N(z)f'(z^{B^N}) = -\left(c_0'(z)f(z) + c_1'(z)f(z^B) + \dots + c_N'(z)f(z^{B^N})\right)$$

et le second membre est mahl´erien, ce qui fait que f 0 est mahl´erienne.

Si le corps est de caract´eristique nulle, on peut parler de primitive. Cependant une primitive de s´erie mahl´erienne n'est pas n´ecessairement mahl´erienne.

#### CHAPITRE 3. ÉQUATIONS DE MAHLER LINÉAIRES

Exemple 10 : La série à coefficients rationnels

$$\ln \frac{1}{1-z} = \sum_{n>1} \frac{z^n}{n},$$

dont la dérivée est mahlérienne puisque rationnelle, n'est pas mahlérienne.

Supposons qu'elle satisfasse une relation de dépendance

$$c(z) + \sum_{k=0}^{N} c_k(z) \ln \frac{1}{1 - z^{B^k}} = 0$$

dans laquelle c(z) et les  $c_k(z)$  sont des polynômes. A priori cette égalité est formelle, mais elle a aussi un sens du point de vue analytique, si z est une variable complexe de module strictement plus petit que 1. L'évaluation de la limite du membre gauche en un point  $\zeta$  qui est une racine  $B^N$ -ième de l'unité sans être une racine  $B^{N-1}$ -ième de l'unité, montre que le polynôme  $c_N(z)$  est divisible par le polynôme  $(z^{B^N}-1)/(z^{B^{N-1}}-1)$  car seul le dernier terme est susceptible d'avoir une limite infinie. Il en résulte que dans une telle relation le polynôme  $c_N(z)$  est soit nul soit de degré non nul.

Si la série est mahlérienne, on peut tenir le raisonnement suivant. Partant de 1, qui forme une famille libre, on adjoint successivement  $\ln(1-z)^{-1}$  (celle-ci n'est pas rationnelle et la famille est encore libre),  $\ln(1-z^B)^{-1}$ , etc, jusqu'au premier N telle que la famille soit liée, c'est-à-dire vérifie une relation

$$c(z) + \sum_{k=0}^{N} c_k(z) \ln \frac{1}{1 - z^{B^k}} = 0$$

avec  $c_N \neq 0$ . On impose à c et aux  $c_k$  d'être des polynômes, puis on dérive, ce qui donne après simplification par le produit des  $1 - z^{B^k}$ ,  $0 \leq k \leq N$ ,

$$C(z) + \sum_{k=0}^{N} c'_{k}(z) \ln \frac{1}{1 - z^{B^{k}}} = 0$$

et  $c'_N$  n'est pas nul d'après notre remarque. Ceci permet de fabriquer une équation d'ordre plus petit en combinant les deux précédentes et contredit la minimalité de N. Ainsi  $\ln (1-z)^{-1}$  n'est pas mahlérienne.

Le même raisonnement permet de prouver que les  $1/(1-z)^{\alpha}$  avec  $\alpha$  réel positif non entier ne sont pas mahlériennes.

Le produit de Hadamard de deux séries mahlériennes n'est généralement pas mahlérien.

Exemple 11 : La série génératrice du nombre de partitions binaires

$$b(z) = \prod_{k \ge 0} \frac{1}{1 - z^{2^k}}$$

est évidemment mahlérienne et il en est de même de

$$f(z) = \sum_{k>0} z^{2^k}.$$

Si le produit de Hadamard

$$a(z) = b(z) \odot f(z) = \sum_{k>0} b_{2^k} z^{2^k}$$

est mahlérien, la suite des coefficients vérifie une relation de récurrence de la forme

$$a_n = c_{0,1} a_{n-1} + c_{0,2} a_{n-2} + \dots + c_{1,0} a_{n/2} + c_{1,1} a_{(n-1)/2} + \dots$$

En prenant pour n une puissance de 2 et en remarquant que les  $a_{n-1}$ ,  $a_{n-2}$ ,  $a_{(n-1)/2}$ , etc sont alors nuls, on constate que la suite  $(b_{2^k})$  est solution d'une récurrence avec décalage

$$b_{2^k} = c_{1,0} \, b_{2^{k-1}} + c_{2,0} \, b_{2^{k-2}} + \cdots$$

et est donc rationnelle. Ceci est incompatible avec le fait que  $\ln b_{2^k}$  a une croissance en  $k^2$  [23].

#### <span id="page-38-0"></span>3.2 Solutions formelles

Le fait que l'opérateur de Mahler soit local, c'est-à-dire utilise une substitution qui laisse 0 invariant, permet une approche formelle que nous allons abondamment utiliser.

La donnée est une équation de Mahler linéaire

$$c_0(z)f(z) + c_1(z)f(z^B) + \dots + c_N(z)f(z^{B^N}) = b(z)$$

et les solutions f(z) sont ici des séries formelles de  $\mathbb{K}[[z]]$  ou  $\mathbb{K}((z))$ . Les coefficients  $c_k$  sont des fractions rationnelles, l'entier N vaut au moins 1 et le coefficient  $c_N(z)$  n'est pas nul. Le second membre est au choix une fraction rationnelle ou une série formelle. En multipliant au besoin l'équation par un dénominateur commun des  $c_k$  nous pouvons supposer que ceux-ci sont des polynômes.

#### <span id="page-38-1"></span>3.2.1 Réduction au cas $c_0 \neq 0$

Nous allons montrer que l'on peut ramener l'équation proposée à une équation équivalente dans laquelle le coefficient  $c_0(z)$  est non nul.

En appliquant les opérateurs de B-section aux deux membres de l'équation, plusieurs fois s'il le faut, l'équation est transformée en un système d'équations de Mahler, toutes d'ordre strictement plus petit que N et ayant toutes un coefficient  $c_0$  non nul, à moins que tous leurs coefficients  $c_k$  ne soient nuls. Plus précisément nous construisons un B-arbre dont la racine est étiquetée par l'équation de départ et tel que chaque nœud a pour fils les équations obtenues en appliquant à l'équation qui étiquette ce nœud les opérateurs  $S_r$ . Les feuilles sont étiquetées par les équations qui ont un  $c_0$  non nul ou un membre gauche nul.

EXEMPLE 12: En appliquant les opérateurs indiqués à gauche, l'équation 2-Mahler

$$(1+z^{16}+z^{18})M^2f-z^{32}M^3f+(1-z^{40}+z^{42}+z^{43})M^4f+z^{59}M^5f=1+z^{15}$$

fournit le système

$$\begin{array}{cccccccccccccccccccccccccccccccccccc$$

dont la dernière équation montre d'ailleurs qu'il n'a pas de solution. Si on ne garde que les feuilles de l'arbre, le système se réduit à

$$\begin{array}{cccccccccccccccccccccccccccccccccccc$$

#### CHAPITRE 3. ÉQUATIONS DE MAHLER LINÉAIRES

$$(1+z^{16}+z^{18})M^2f-z^{32}M^3f+(1-z^{40}+z^{42}+z^{43})M^4f+z^{59}M^5f=1+z^{15}$$
 
$$(1+z^8+z^9)Mf-z^{16}M^2f+(1-z^{20}+z^{21})M^3f=1$$
 
$$z^{21}M^3f+z^{29}M^4f=z^7$$
 
$$0=0$$
 
$$z^{10}M^2f+z^{14}M^3f=z^3$$
 
$$z^5Mf+z^7M^2f=0$$
 
$$0=z$$
 
$$0=0$$
 
$$z^{2}f+z^3Mf=0$$

Figure 3.1

La racine de l'arbre est étiquetée par l'équation proposée et les descendants sont étiquetés par les sections de cette équation. Ainsi les feuilles de l'arbre donnent un système dans lequel toutes les équations à premier membre non nul ont un  $c_0$  non nul.

D'une façon générale ce système est équivalent à l'équation de départ parce que

$$P = \sum_{0 \le r < B} z^r M S_r P$$
 pour  $P \in \mathbb{K}(z)[M], \ \omega_M(P) > 0$ 

et

$$b = \sum_{0 \le r \le B} z^r M S_r b$$
 pour  $b \in \mathbb{K}[[z]]$ 

 $(S_r P)$  est le composé de deux endomorphismes, alors que  $S_r b$  est l'image de b par l'opérateur  $S_r$ ). D'ailleurs les étiquettes des feuilles déterminent toutes les étiquettes de l'arbre, grâce à l'unicité de l'écriture en base B des entiers. Il y a dans le système des équations à membre gauche non nul si et seulement si c'est le cas pour l'équation initiale (d'après l'égalité  $P = \sum z^r M S_r P$ ) et les membres droits dépendent linéairement du membre droit de l'équation initiale car ils ont été obtenus par application des opérateurs de B-section. Nous avons ainsi prouvé le lemme suivant.

<span id="page-39-0"></span>Lemme 6. Une équation de Mahler

$$Af = b$$
,

avec  $A \in \mathbb{K}(z)[M]$ ,  $A \neq 0$  et  $\omega_M(A) > 0$ , est équivalente à un système

$$\begin{cases} A_1 f &= b_1 \\ A_2 f &= b_2 \\ \vdots &\vdots \\ A_m f &= b_m. \end{cases}$$

dans lequel les  $A_i$  appartiennent à  $\mathbb{K}(z)[M]$  et sont non tous nuls. De plus les  $A_i$  non nuls ont une valuation (par rapport à M) qui est nulle et un degré strictement plus petit que celui de A. Enfin les  $b_i$  dépendent linéairement de b.

Supposons maintenant que nous ayons un système (S):

$$\begin{cases}
A_1 f &= b_1 \\
A_2 f &= b_2 \\
\vdots &\vdots \\
A_m f &= b_m
\end{cases}$$

dans lequel les  $A_i$  sont dans  $\mathbb{K}(z)[M]$  et non tous nuls.

Notons D le pgcd des  $A_i$ , ou des  $A_i$  non nuls si l'on préfère. Dans le système (S), il y a (au moins) un opérateur  $A_i$  de degré minimal en M, disons  $A_1$ . Nous divisons euclidiennement chaque  $A_i$ ,  $2 \le i \le m$ , par  $A_1$ , ce qui s'écrit

$$A_i = Q_i A_1 + R_i$$
 avec  $R = 0$  ou  $\deg R < \deg A_1$ 

et nous remplaçons le système ( $\mathcal{S}$ ) par le système équivalent ( $\mathcal{S}'$ )

$$\begin{cases}
A_1 f &= b_1 \\
R_2 f &= b_2 - Q_2 b_1 \\
\vdots &\vdots \\
R_m f &= b_m - Q_m b_1.
\end{cases}$$

L'itération de ce procédé fournit un système  $(S^{\omega})$  équivalent à (S), qui est de la forme

$$\begin{cases}
Df &= b \\
0 &= b'_{2} \\
\vdots &\vdots \\
0 &= b'_{m}.
\end{cases}$$

En effet les opérateurs qui apparaissent dans les membres gauches des équations sont tous dans l'idéal (D) et cette suite de divisions euclidiennes n'est qu'une petite généralisation de l'algorithme d'Euclide, d'ailleurs classique dans la réduction des matrices sur un anneau principal. Enfin les  $b'_i$  sont obtenus à partir des  $b_i$  par application d'opérateurs pris dans  $\mathbb{K}(z)[M]$ .

<span id="page-40-0"></span>**Lemme 7.** Soit (S) un système d'équations de Mahler

$$\begin{cases}
A_1 f = b_1 \\
A_2 f = b_2 \\
\vdots & \vdots \\
A_m f = b_m
\end{cases}$$

où les  $A_i$ ,  $1 \le i \le m$ , sont dans  $\mathbb{K}(z)[M]$  et non tous nuls de pgcd D. Ce système est équivalent à un système  $(S^{\omega})$ 

$$\begin{cases}
Df &= b'_1 \\
0 &= b'_2 \\
\vdots &\vdots \\
0 &= b'_m
\end{cases}$$

dans lequel les second membres  $b'_i$  dépendent linéairement des  $b_i$ .

#### CHAPITRE 3. ÉQUATIONS DE MAHLER LINÉAIRES

Exemple 13 : Prenons le système (avec B=2)

$$\left\{ \begin{array}{lll} (1+z^4)f(z) + (z+z^5-z^8)f(z^2) + (1-2z^{10})f(z^4) + (z^4-z^{14})f(z^8) & = & z+z^5 \\ f(z) + zf(z^2) + z^6f(z^4)z^{10}f(z^8) & = & 1+z+z^2 \end{array} \right. \eqno(1)$$

En divisant par l'opérateur  $1 + zM + z^6M^2 + z^{10}M^3$ , qui apparaît dans l'équation (2), nous obtenons

$$\begin{cases} f(z) + zf(z^2) + z^6f(z^4) + z^{10}f(z^8) &= 1 + z + z^2 \\ (1 - z^6 - 2z^{10})f(z) + (z - z^7 - 2z^{11} + z^{14})f(z^2) + z^{16}f(z^4) &= 1 + z + z^2 - z^7 - z^{10} - 2z^{11} - z^{12} \end{cases}$$
(2)

puis en utilisant l'équation (3)

$$\begin{cases} (1-z^6-2z^{10})f(z) + (z-z^7-2z^{11}+z^{14})f(z^2) + z^{16}f(z^4) &= 1+z+z^2-z^7-z^{10}-2z^{11}-z^{12} \\ f(z) + zf(z^2) &= 2z^2+z+3 \end{cases} \tag{3}$$

et enfin avec (4)

$$\begin{cases}
f(z) + zf(z^2) &= 3 + z + 2z^2 \\
0 &= 2 + z^2 - 3z^6 - 2z^8 - 5z^{10} - 3z^{12} + 3z^{14} + z^{16} + 2z^{18}
\end{cases} (4)$$

La conjonction des deux lemmes précédents permet d'énoncer le théorème de réduction suivant.

Théorème 4. Une équation de Mahler

$$Af = b$$
.

avec  $A \in \mathbb{K}(z)[M]$  non nul, est équivalente à un système d'équations de Mahler

$$\begin{cases}
Df &= b'_1 \\
0 &= b'_2 \\
\vdots &\vdots \\
0 &= b'_m
\end{cases}$$

dans lequel D est dans  $\mathbb{K}(z)[M]$  et de valuation nulle. De plus les  $b_i'$  dépendent  $\mathbb{K}$ -linéairement des  $b_i$ ,  $1 \leq i \leq m$ .

DÉMONSTRATION. Nous obtenons ce résultat en appliquant autant de fois que nécessaire le lemme 6 suivi du lemme 7. Les degrés des opérateurs obtenus à chaque étape décroissent strictement et l'algorithme se termine bien en un nombre fini de pas.

Pour une équation homogène il n'y a pas de contraintes sur le second membre et l'énoncé est plus simple.

Corollaire 6. Une équation de Mahler homogène

$$Af = 0$$
.

avec  $A \in \mathbb{K}(z)[M]$  non nul, est équivalente à une équation de Mahler

$$Df = 0$$

dans lequel D est dans  $\mathbb{K}(z)[M]$  et de valuation nulle.

#### <span id="page-42-0"></span>3.2.2 R´eduction `a un syst`eme fini d'´equations

Nous pouvons d´esormais ne plus consid´erer que des ´equations de Mahler dont le coefficient c<sup>0</sup> est non nul,

$$\sum_{k=0}^{N} c_k(z) f(z^{B^k}) = b(z).$$

Notre but est ici de montrer que la r´esolution `a une pr´ecision donn´ee dans l'espace des s´eries formelles d'une ´equation de Mahler se scinde en deux probl`emes, obtenus en coupant la s´erie formelle cherch´ee `a un certain niveau, l'entier critique.

#### D´efinition 16. Soit

$$\sum_{k=0}^{N} c_k(z) f(z^{B^k}) = b(z)$$

une ´equation de Mahler dont les coefficients c0(z), . . . , c<sup>N</sup> (z) et b(z) sont des s´eries formelles avec c0(z) non nul. Nous notons δ<sup>k</sup> la valuation de la s´erie ck(z). L'entier critique est

$$D = \left| \max_{1 \le k \le N} \frac{B^k \delta_0 - \delta_k}{B^k - 1} \right|.$$

Pour ´etudier une ´equation de Mahler, il faut d'abord mettre en valeur les valuations :

$$c_k(z) = z^{\delta_k} C_k(z) = \sum_{j \ge \delta_k} c_{k,j} z^j.$$

Nous distinguons partie basse et partie haute :

z

$$\underline{f}(z) = \sum_{n=0}^{D-\delta_0} f_n z^n,$$

$$f(z) = \underline{f}(z) + z^{D-\delta_0+1} F(z),$$

$$\underline{b}(z) = \sum_{n=0}^{D} b_n z^n,$$

$$b(z) = \underline{b}(z) + z^{D+1} \overline{b}(z),$$

$$D^{D+1}E(z) = b(z) - \sum_{k=0}^{N} c_k(z) \underline{f}(z^{B^k}),$$

$$\lambda_k = \delta_k + (B^k - 1)(D - \delta_0 + 1) \ge 1.$$

Enfin la notation classique [z n ]g(z) d´esigne le coefficient de z <sup>n</sup> dans la s´erie g(z),

$$[z^n] \sum_k g_k z^k = g_n.$$

La d´emonstration s'appuie sur une id´ee g´eom´etrique simple, qui apparait clairement dans l'exemple de la page et dans la figure [3.2.](#page-43-0) Avec toutes ces notations le coefficient de z <sup>m</sup> dans le premier membre de l'´equation

$$\sum_{k=0}^{N} c_k(z) f(z^{B^k}) = b(z)$$

#### CHAPITRE 3. ÉQUATIONS DE MAHLER LINÉAIRES

<span id="page-43-0"></span>Figure 3.2

Les équations de Mahler se prêtent à une vision géométrique de type polygone de Newton. A un terme  $c_k(z) f(z^{B^k})$  de l'équation correspond la droite d'équation  $m = B^k n + \delta_k$ , où  $\delta_k$  est la valuation de  $c_k(z)$ . Les degrés de liberté sont associés aux sommets du convexe C limité par ces droites.

est

$$\sum_{k=0}^{N} \sum_{j=\delta_k}^{m} c_{k,j} [z^{m-j}] f(z^{B^k}).$$

Pour

$$m > \max_{k=1\cdots N} \frac{B^k \delta_0 - \delta_k}{B^k - 1},$$

et  $1 \le k \le N$ , on a

$$m > \frac{B^k \delta_0 - \delta_k}{B^k - 1}$$

et a fortiori

$$(m-\delta_0)B^k > m-j \text{ si } j \geq \delta_k.$$

Ainsi pour  $n \geq m - \delta_0$  le monôme  $f_n z^n$  de la série f(z) produit dans  $f(z^{B^k})$  un terme de valuation au moins égale à  $nB^k$  et donc strictement plus grande que m-j pour  $j \geq \delta_k$ : il a une contribution nulle dans le terme d'indice  $k=1\ldots N$ :

$$\sum_{j=\delta_k}^{d_k} c_{k,j}[z^{m-j}] f(z^{B^k}).$$

Il en est de même pour le terme d'indice k=0 si  $n>m-\delta_0$  car le z, qui intervient dans le terme d'indice 0 de l'équation, est de valuation 1. Quant au monôme  $f_{m-\delta_0}z^{m-\delta_0}$  il fournit exactement  $c_{0,\delta_0}f_{m-\delta_0}$  dans l'équation qui exprime l'égalité des coefficients de  $z^m$  dans les deux membres de l'équation de Mahler.

Ainsi le syst`eme lin´eaire infini associ´e `a l'´equation est-il triangulaire inf´erieur `a partir du rang D + 1. Sa r´esolution se divise donc en deux sous-probl`emes : d'une part l'´etude du syst`eme lin´eaire qui exprime l'´egalit´e des coefficients de z <sup>m</sup> dans les deux membres de l'´equation pour m = 0, . . . , D et ce syst`eme ne porte que sur les inconnues f0, . . . , fD−δ<sup>0</sup> , d'autre part le d´evidement de la relation de r´ecurrence qui permet de calculer les f<sup>n</sup> d'indices sup´erieurs.

<span id="page-44-0"></span>Exemple 14 : Consid´erons l'´equation homog`ene d'ordre 2

$$z^{3} (1+z)^{4} f(z) - (1+4z^{2}-z^{3}+z^{4}-10z^{5}-6z^{6}-5z^{7}) f(z^{2}) - (z^{2}+1)^{5} f(z^{4}) = 0.$$

Ici δ<sup>0</sup> = 3 et δ<sup>1</sup> = δ<sup>2</sup> = 0, ce qui donne D = 6 et D − δ<sup>0</sup> = 3. Cela signifie que le syst`eme qui d´etermine la partie inf´erieure des solutions s'obtient en consid´erant le coefficient de z <sup>n</sup> dans l'´equation pour n allant de 0 `a 6 et porte sur les inconnues f0, . . . , f3. Le d´ebut de la matrice infinie du syst`eme montre bien cette situation,

$$\begin{pmatrix} -2 & 0 & 0 & 0 & 0 & 0 & 0 & 0 \\ 0 & 0 & 0$$

La r´esolution du petit syst`eme fournit f<sup>0</sup> = f<sup>1</sup> = f<sup>2</sup> = 0 et f<sup>3</sup> est arbitraire. Ainsi l'espace des solutions est de dimension 1. Par it´eration nous obtenons `a z <sup>14</sup> pr`es,

$$f(z) = f_3 \left( z^3 - 4z^4 + 10z^5 - 21z^6 + 34z^7 - 52z^8 + 88z^9 - 130z^{10} + 155z^{11} - 199z^{12} + 307z^{13} + \cdots \right).$$

En r´eduisant modulo 2, une variante de la suite de Rudin-Shapiro [\[3,](#page-228-7) p. 244] apparaˆıt,

$$u(z) = z^3 + z^6 + z^{11} + z^{12} + z^{13} + z^{15} + z^{19} + \cdots$$

Clairement la m´ethode pr´ec´edente permet de traiter des ´equations plus g´en´erales.

D´efinition 17. Une ´equation de Mahler lin´eaire g´en´erale est une ´equation de la forme

$$\sum_{k=0}^{N} c_k(z) f(\phi_k(z)) = b(z),$$

pour laquelle les coefficients ck(z), le second membre b(z) et les φk(z) sont des s´eries formelles avec

$$\phi_0(z) = z,$$

$$\omega_k = \omega(\phi_k) > 1 \quad (k = 1 \dots N)$$

et toujours

$$c_0(z) \neq 0.$$

Exemple 15 : Les op´erateurs de Mahler M<sup>B</sup> relatifs `a des entiers B distincts commutent et forment mˆeme une famille stable par composition. Les ´equations associ´ees aux op´erateurs de l'alg`ebre K[z,(MB)B≥2],

$$c_0(z) f(z) + \sum_{k=1}^{N} c_k(z) f(z^{B_k}) = b(z),$$

sont des ´equations de Mahler g´en´erales, dans la mesure o`u c0(z) n'est pas nul.

#### CHAPITRE 3. EQUATIONS DE MAHLER LIN ´ EAIRES ´

D´efinition 18. Pour une ´equation de Mahler g´en´erale

$$\sum_{k=0}^{N} c_k(z) f(\phi_k(z)) = b(z),$$

l'entier critique est

$$D = \left[ \max_{k=1\cdots N} \frac{\omega_k \delta_0 - \delta_k}{\omega_k - 1} \right].$$

La r´esolution num´erique se fait encore en deux temps : r´esolution d'un syst`eme lin´eaire pour la partie basse et, s'il y a des solutions, it´eration pour obtenir la partie haute `a une pr´ecision donn´ee. D'ailleurs on peut g´en´eraliser encore un peu la situation. La propri´et´e utile de φ<sup>0</sup> est d'ˆetre r´eversible (id est inversible au sens de la composition des s´eries formelles). En effet si tel est le cas, en notant φ [−1] 0 la s´erie r´everse, l'´equation se transforme en

$$a_0(t)f(t) + \sum_{k=1}^{N} a_k(t)f(\chi_k(t)) = E(t),$$

avec

$$a_k(t) = c_k(\phi_0^{[-1]}(t)), \quad k = 0 \cdots N, \quad E(t) = b(\phi_0^{[-1]}(t)),$$
  
$$\chi_k(t) = \phi_k(\phi_0^{[-1]}(t)), \quad k = 1 \cdots N.$$

Les propri´et´es d'existence, d'unicit´e ou de dimension de l'espace des solutions S sont conserv´ees dans la composition par une s´erie r´eversible et les r´esultats qualitatifs sont encore valables. Pour ce qui est du calcul, la connaissance de φ [−1] 0 (en utilisant le th´eor`eme de Lagrange, par exemple) n'est indispensable que si l'on d´esire connaˆıtre explicitement les solutions. En effet chaque χ<sup>k</sup> a la mˆeme valuation que le φ<sup>k</sup> correspondant et le nombre D est toujours le mˆeme. On peut donc ´etudier la vacuit´e de S, d´eterminer la dimension de S et mˆeme calculer les solutions `a une pr´ecision donn´ee en r´esolvant le syst`eme lin´eaire correspondant.

La recherche des coefficients fD−δ0+1, . . . peut ˆetre exprim´ee en termes de s´eries. La substitution dans l'´equation de Mahler g´en´erale de l'expression

$$f = \underline{f} + z^{D - \delta_0 + 1} F$$

donne pour F une ´equation de point fixe

$$C_0(z)F(z) + \sum_{k=1}^{N} z^{\lambda_k} C_k(z) \Phi_k(z)^{D-\delta_0+1} F(z^{\omega_k} \Phi_k(z)) = E(z),$$

avec

$$\lambda_k = \delta_k + (\omega_k - 1)(D - \delta_0 + 1) \ge 1$$

et Ck(0) 6= 0. Au passage remarquons que la d´efinition de E(z) est correcte parce que

$$\sum_{k=0}^{N} c_k(z) \underline{f}(\phi_k(z)) = \underline{b}(z) \quad \text{modulo } z^{D+1}.$$

Cette nouvelle ´equation poss`ede une unique solution parce que le syst`eme infini correspondant est triangulaire inf´erieur avec des 1 sur la diagonale. L'application qui `a une s´erie g associe

$$\frac{E(z) - \sum_{k=1}^{N} z^{\lambda_k} C_k(z) \Phi_k(z)^{D - \delta_0 + 1} g(z^{\omega_k} \Phi_k(z))}{C_0(z)}$$

est une contraction affine de K [[z]] et poss`ede donc un unique point fixe, qui est F, en utilisant le fait que K[[z]] muni de sa m´etrique usuelle est complet.

Th´eor`eme 5. La non-vacuit´e et la dimension de l'espace des solutions d'une ´equation de Mahler lin´eaire g´en´erale

$$\sum_{k=0}^{N} c_k(z) f(\phi_k(z)) = b(z)$$

sont d´etermin´ees par la r´esolution d'un syst`eme lin´eaire S constitu´e de D+1 ´equations en les inconnues f0, · · · , fD−δ<sup>0</sup> , lequel est obtenu en consid´erant les coefficients de 1, z, · · · , z<sup>D</sup> dans l'´equation de Mahler.

La partie basse des solutions est obtenue par la r´esolution du syst`eme S.

La partie haute est d´etermin´ee par it´eration d'un op´erateur contractant.

Corollaire 7. Une s´erie f(z) solution d'une ´equation de Mahler g´en´erale homog`ene

$$\sum_{k=0}^{N} c_k(z) f(\phi_k(z)) = 0$$

dont les coefficients f<sup>n</sup> sont nuls pour n ≤ D − δ<sup>0</sup> est la s´erie nulle.

La m´ethode de r´esolution fournit un crit`ere d'Eisenstein.

<span id="page-46-0"></span>Corollaire 8. Soient A un anneau int`egre, K son corps des fractions et f ∈ K[[z]] une s´erie mahl´erienne. Il existe un ´el´ement non nul a ∈ A tel que la s´erie

$$\sum_{n\geq 0} f_n a^n z^n$$

soit mahl´erienne `a coefficients dans A.

Demonstration ´ . La r´esolution de la partie basse d'une ´equation minimale `a coefficients dans A satisfaite par f(z) fournit des coefficients f<sup>n</sup> avec un certain d´enominateur d, qui est d'ailleurs un mineur de la matrice du syst`eme. L'obtention de la partie haute provoque `a chaque cran la division par le coefficient de plus bas degr´e de c0(z). Il suffit de prendre pour a le produit de d et de ce coefficient.

Remarquons que l'entier critique D est inf´erieur ou ´egal `a 2 δ<sup>0</sup> et que l'espace des solutions est de dimension au plus D − δ<sup>0</sup> + 1, ce qui est moindre que δ<sup>0</sup> + 1. Cependant une majoration plus naturelle de la dimension est fournie par la proposition suivante.

Proposition 14. La dimension de l'espace des solutions d'une ´equation de Mahler g´en´erale homog`ene,

$$\sum_{k=0}^{N} c_k(z) f(\phi_k(z)) = 0,$$

est moindre que N.

#### CHAPITRE 3. EQUATIONS DE MAHLER LIN ´ EAIRES ´

Demonstration ´ . La matrice infinie qui d´etermine les coefficients d'une solution est plong´ee dans le quadrant positif de R 2 , les coefficients ´etant affect´es aux points dont les deux coordonn´ees sont des entiers naturels. Il existe une partie convexe C (cf. figure [3.2\)](#page-43-0) dans laquelle tous les coefficients sont nuls. Elle est limit´ee par les droites ∆<sup>k</sup> d'´equation m = ωkn + δ<sup>k</sup> pour 0 ≤ k ≤ N. Dans ces ´equations m est l'indice de ligne ou ordonn´ee et n est l'indice de colonne ou abscisse. L'axe des ordonn´ees est orient´e de fa¸con inhabituelle pour respecter l'´ecriture des matrices. La fronti`ere de cette partie convexe C est constitu´ee d'une part de l'axe des abscisses et d'autre part de segments des droites ∆<sup>k</sup> avec 1 ≤ k ≤ N et d'une demi-droite de ∆0. Plus pr´ecis´ement seules certaines droites ∆<sup>k</sup> contribuent `a la fronti`ere, suivant les valeurs des pentes ω<sup>k</sup> et des ordonn´ees `a l'origine δk. De plus les pentes de celles qui apparaissent vont en d´ecroissant strictement quand on parcourt la fronti`ere depuis l'origine. Il en r´esulte que la fronti`ere ne peut pas comporter plus de N segments ou demi-droites dans cette partie qui n'est pas l'axe des abscisses et le convexe C ne peut avoir plus de N coins ou plus vulgairement points extr´emaux.

D´evider la r´ecurrence qui d´efinit une solution revient `a consid´erer successivement les lignes de la matrice. Chaque ligne est limit´ee `a droite par la partie C et a une longueur enti`ere. Si elle n'est pas plus longue que la ligne pr´ec´edente, elle fournit une contrainte sur les termes d´ej`a d´efinis et cela ne peut que diminuer la dimension de l'espace des solutions. Si elle est plus longue que la pr´ec´edente, ce ne peut ˆetre que d'une unit´e car les pentes des droites ∆<sup>k</sup> sont plus grandes que 1. Dans ce cas ou bien le coefficient extrˆeme est non nul et l'´equation correspondante d´etermine un nouveau terme de la suite, ce qui n'accroˆıt pas la dimension de l'espace des solutions ou bien le coefficient extrˆeme est nul et il est alors possible que cette dimension augmente de 1. Ce coefficient ne peut ˆetre nul que s'il y a un ph´enom`ene de collision ; deux droites ∆<sup>k</sup> se rencontrent en un point `a coordonn´es enti`eres et les contributions s'annulent, ce qui ne donnent pas de contrainte sur le dernier terme de la suite. On voit ainsi que la dimension ne peut pas exc´eder le nombre de points extr´emaux `a coordonn´ees enti`eres. Ceci n'est d'ailleurs encore qu'une grossi`ere majoration car les coefficients de la matrice associ´es doivent ˆetre nuls et il se peut que les autres ´equations imposent encore des contraintes. En tous cas ceci donne la majoration cherch´ee car le nombre de points extr´emaux de C ne peut pas exc´eder N.

La d´emonstration pr´ec´edente fournit en prime un moyen d'estimer la dimension de l'espace des solutions d'une ´equation de Mahler, qui s'appuie sur un graphique comme celui de la figure [3.2.](#page-43-0) Pour chaque point extr´emal, marqu´e d'un •, on regarde si les termes de plus bas degr´e des coefficients correspondants `a cette intersection s'annulent. Seules les annulations de ce type peuvent apporter un degr´e de libert´e et ce comptage permet de majorer la dimension.

Dans la pratique, il est fr´equent que δ<sup>0</sup> = 0 (le coefficient c0(z) est de valuation nulle) et la discussion sur l'existence se ram`ene `a la consid´eration des coefficients constants.

Exemple 16 : Notons pB(n, m) le nombre de fa¸cons d'´ecrire un entier naturel n comme somme de m puissances de B, c'est-`a-dire le nombre de partitions B-aires de n en m sommants. La s´erie g´en´eratrice

$$P_B(u,z) = \sum_{n,m \ge 0} p_B(n,m) z^n u^m$$

vaut

$$P_B(u,z) = \prod_{k\geq 0} \frac{1}{1 - uz^{B^k}}$$

et elle v´erifie l'´equation

$$(1 - uz)P_B(u, z) = P_B(u, z^B)$$

avec

$$P_B(u,0)=1.$$

Sa r´esolution est imm´ediate et donne une formule analogue `a la formule d'Euler pour les partitions d'entiers usuelles,

$$P_B(u,z) = 1 + \sum_{k \ge 0} \frac{uz^{B^k}}{(1 - uz) \cdots (1 - uz^{B^k})}.$$

Combinatoirement elle exprime la classification des partitions B-aires suivant le plus grand sommant.

Exemple 17 : Un mot `a bord sur un alphabet A est un mot de la forme bwb o`u w ∈ A<sup>∗</sup> et b ∈ A<sup>+</sup>. M. R´egnier a montr´e dans [\[61\]](#page-230-11) que la s´erie g´en´eratrice b(z) qui ´enum`ere les mots `a bord sur un alphabet de taille q v´erifie l'´equation

$$(1 - qz)(1 - qz^2)b(z) + (1 - qz^2)b(z^2) = qz^2.$$

Le syst`eme associ´e a l'allure suivante,

$$\begin{pmatrix} 2 & 0 & 0 & 0 & 0 & 0 \\ -q & 1 & 0 & 0 & 0 & 0 \\ -2 q & 1 - q & 1 & 0 & 0 & 0 \\ q^2 & -q & -q & 1 & 0 & 0 \\ 0 & q^2 - q & 1 - q & -q & 1 & 0 \\ 0 & 0 & q^2 & -q & -q & 1 \end{pmatrix} \begin{pmatrix} b_0 \\ b_1 \\ b_2 \\ b_3 \\ b_4 \\ b_5 \end{pmatrix} = \begin{pmatrix} 0 \\ 0 \\ q \\ 0 \\ 0 \\ 0 \end{pmatrix}$$

et se r´esout imm´ediatement pour fournir

$$b(z) = q z^{2} + q^{2} z^{3} + q (q - 1 + q^{2}) z^{4} + q^{2} (q - 1 + q^{2}) z^{5} + q^{2} (q^{2} - 1 + q^{3}) z^{6} + q^{3} (q^{2} - 1 + q^{3}) z^{7} + \cdots$$

<span id="page-48-0"></span>Exemple 18 : Soient u et v deux mots sur A, un alphabet de q lettres. L. Guibas et A. Odlyzko [\[41\]](#page-229-6) ont d´efini la corr´elation de u sur v (l'op´eration n'est pas commutative). C'est un mot γ(u, v) sur l'alphabet {0, 1} de mˆeme longueur que u et qui est obtenue de la fa¸con suivante : on ´ecrit le mot u et en dessous le mot v ; si u et v co¨ıncident dans la partie o`u ils se chevauchent, la premi`ere lettre de γ(u, v) est 1 et sinon 0. Ensuite on d´ecale v d'un cran vers la droite et on compare `a nouveau les deux mots dans leur partie commune ; ceci fournit la deuxi`eme lettre de γ(u, v). On r´eit`ere la proc´edure jusqu'`a la derni`ere lettre de u. Avec par exemple, A = {a, b}, u = aababba et v = babbaa, nous obtenons γ(u, v) = 0010010, comme on le voit ci-dessous :

$$\begin{array}{cccccccccccccccccccccccccccccccccccc$$

Nos deux auteurs ´etudient plus particuli`erement l'autocorr´elation (cas o`u u = v) et caract´erisent l'ensemble Γ des γ(u, u) pour u ∈ A<sup>∗</sup> . Ils montrent en particulier que la s´erie g´en´eratrice, fγ, du nombre de mots de longueur n dont l'autocorr´elation s'´ecrit 10 · · · 0γ, o`u γ est un mot donn´e de longueur c pris dans Γ, v´erifie l'´equation de Mahler

$$z^{c}(1-qz)f(z) + [z^{c} + (1-qz)P_{\gamma}(z)]f(z^{2}) = 2k(\gamma)z^{2c}[z^{c} + (1-qz)P_{\gamma}(z)],$$

dans laquelle k(γ) est le nombre de mots d'autocorr´elation γ et

$$P_{\gamma}(z) = \sum_{0 \le k < c} \gamma_k z^k$$

(les mots sont index´es `a partir de 0 et γ<sup>k</sup> est la lettre d'indice k de γ). Apparemment, nous devons consid´erer que pour n = c l'autocorr´elation est γ lui-mˆeme, c'est-`a-dire que la premi`ere lettre de γ, qui est un 1, se superpose avec le 1 qui est en tˆete de 10 · · · 0γ.

Pour γ = ε, le mot vide, nous avons P<sup>ε</sup> = 0 et k(ε) = 1. L'´equation v´erifi´ee par f<sup>ε</sup> est

$$(1 - qz)f(z) + f(z^2) = 2.$$

#### CHAPITRE 3. ÉQUATIONS DE MAHLER LINÉAIRES

Nous obtenons

$$f_{\varepsilon}(z) = 1 + q \sum_{k=0}^{+\infty} \frac{(-1)^k z^{2^k}}{(1 - qz) \cdots (1 - qz^{2^k})}$$

et

$$f_{\varepsilon}(z) = 1 + qz + q(q-1)z^2 + q^2(q-1)z^3 + q(q-1)^2(q+1)z^4 + \cdots$$

De la même façon avec le mot  $\gamma = 1$ , nous avons  $P_1(z) = 1$ , k(1) = q et l'équation

$$z(1-qz)f(z) + (1+(q-1)z)f(z^2) = 2q^2z^2(1+(q-1)z).$$

Elle se résout en

$$f_1(z) = qz \left( 1 + \sum_{k=0}^{+\infty} (-1)^k \frac{z^{2^k}}{1 - qz^{2^k}} \prod_{l=0}^{k-1} \left( 1 + \frac{z^{2^l}}{1 - qz^{2^l}} \right) \right).$$

Plus généralement, si  $\gamma$  est une autocorrélation de longueur  $c \geq 1, g_{\gamma}$ , définie par

$$f_{\gamma}(z) = k(\gamma)z^{c}(1 + zg_{\gamma}(z)),$$

vérifie l'équation réduite

$$(1 - qz)g(z) + z(1 - qz + zb_{\gamma}(z))g(z^{2}) = b_{\gamma}(z)$$

en posant

$$b_{\gamma}(z) = z^{c-1} + (1 - qz) \frac{P_{\gamma}(z) - 1}{z}.$$

Remarquons que  $b_{\gamma}(z)$  est un polynôme malgré les apparences. Par itération, nous obtenons l'expression close

$$f_{\gamma}(z) = k(\gamma)z^{c} \left( 1 + \sum_{k=0}^{+\infty} (-1)^{k} \frac{z^{2^{k}} b_{\gamma}(z^{2^{k}})}{1 - qz^{2^{k}}} \prod_{l=0}^{k-1} \left( 1 + \frac{z^{2^{l}} b_{\gamma}(z^{2^{l}})}{1 - qz^{2^{l}}} \right) \right)$$

c'est-à-dire

$$f_{\gamma}(z) = k(\gamma)z^{c} \left( 1 + \sum_{k=0}^{+\infty} (-1)^{k} \left( P_{\gamma}(z^{2^{k}}) - 1 + \frac{z^{2^{k}c}}{1 - qz^{2^{k}}} \right) \prod_{l=0}^{k-1} \left( P_{\gamma}(z^{2^{l}}) + \frac{z^{2^{l}c}}{1 - qz^{2^{l}}} \right) \right).$$

Pour expliciter  $f_{\gamma}(z)$  il reste à déterminer  $k(\gamma)$ , ce qui se fait récursivement. Par exemple si l'on veut calculer k(1000010010), on considère d'abord

$$f_{\varepsilon}(z) = 1 + qz + q(q-1)z^2 + q^2(q-1)z^3 + q(q-1)^2(q+1)z^4 + \cdots$$

et le coefficient de  $z^2$  donne k(10) = q(q-1). Ceci permet de calculer

$$f_{10}(z) = q(q-1)z^2 + q(q-1)z^4 + q^2(q-1)z^5 + q(q-1)(q^2-1)z^6 + \cdots$$

et  $k(10010) = q^2 (q - 1)$ . On en tire ensuite

$$f_{10010}(z) = g^2(g-1)z^5 + g^2(g-1)z^8 + g^2(g-1)z^{10} + g^2(g-1)^2z^{11} + g^4(g-1)z^{12} + \cdots$$

et  $k(10000010010) = q^2(q-1)^2$  par exemple. Remarquons que les coefficients de  $z^6$  et  $z^7$  dans  $f_{10010}(z)$  sont nuls ce qui signifie qu'il n'y pas de mots d'autocorrélation 110010 ou 1010010.

$$f_{\varepsilon}(z) = 1 + qz + \boxed{q(q-1)z^{2}} + (q^{2} - q) qz^{3} + q(-q^{2} - q + q^{3} + 1) z^{4} + \cdots$$

$$f_{1}(z) = qz \left[1 + z + (q-1)z^{2} + \cdots\right] f_{10}(z) = \boxed{q(q-1)z^{2}} \left[1 + z^{2} + \boxed{qz^{3}} + (q^{2} - 1)z^{4} + \cdots\right]$$

$$f_{10010}(z) = \boxed{q^{2}(q-1)z^{5}} \left[1 + z^{3} + z^{5} + \boxed{(q-1)z^{6}} + q^{2}z^{7} + q^{3}z^{8} + \cdots\right]$$

Figure 3.3

Il y a  $q^2(q-1)^2$  mots d'autocorrélation  $\gamma=10000010010$  sur un alphabet de q lettres. Le calcul se fait récursivement et demande autant d'étapes qu'il y a d'occurrences de 1 dans  $\gamma$ , hormis le 1 de tête.

#### <span id="page-50-0"></span>3.3 Aspect qualitatif et analytique

La partie supérieure de la solution d'une équation de Mahler générale

$$\sum_{k=0}^{N} c_k(z) f(\phi_k(z)) = b(z)$$

s'obtient par la résolution d'une équation de point fixe

$$C_0(z) + \sum_{k=1}^{N} z^{\lambda_k} C_k(z) \Phi_k(z)^{D - \delta_0 + 1} F(z^{\omega_k} \Phi_k(z)) = E(z),$$

qui se déduit simplement de la précédente  $(\phi_k(z) = z^{\omega_k}\Phi_k(z), \Phi_k(0) = 1, etc)$ . Le calcul de F se fait par itération d'un opérateur qui est lui même une somme de N termes et F s'exprime comme une série indexée par les mots sur l'alphabet constitué des entiers de 1 à N. Posons en effet

$$\beta(z) = \frac{E(z)}{C_0(z)},$$

$$\gamma_k(z) = -\Phi_k(z)^{D-\delta_0+1} \frac{C_k(z)}{C_0(z)},$$

ce qui donne

$$F(z) = \beta(z) + \sum_{k=1}^{N} z^{\lambda_k} \gamma_k(z) F(z^{\omega_k} \Phi_k(z))$$

Alors

$$F(z) = \sum_{w \in [1,N]^*} a_w(z),$$

où la famille  $(a_w)$  est définie par

$$a_{\varepsilon}(z) = \beta(z)$$

et

$$a_{kw}(z) = z^{\lambda_k} \gamma_k(z) a_w \left( z^{\omega_k} \Phi_k(z) \right) \quad \text{pour } k \in [1, N].$$

#### CHAPITRE 3. ÉQUATIONS DE MAHLER LINÉAIRES

**Proposition 15.** Si les séries formelles  $\Phi_1, \ldots, \Phi_N$  définissent des fonctions analytiques au voisinage de 0, alors il en est de même des solutions formelles d'une équation de Mahler générale.

DÉMONSTRATION. En effet choisissons un réel  $\rho > 0$  tels que les fonctions  $\beta, \gamma_1, \ldots, \gamma_N, \Phi_1, \ldots, \Phi_N$  soient analytiques dans le disque  $\Delta(0, \rho)$  et majorée en module par une constante A dans ce disque. Il vient

$$|a_{kw}(z)| \le A|z| |a_w(z)|,$$

$$|a_w(z)| < \rho^{\ell} A^{\ell+1}$$

et

$$\left| \sum_{|w|=\ell} a_w(z) \right| \le A(AN\rho)^{\ell}$$

si  $|z| \le \rho$ . Il y a donc convergence normale de la série dans ce disque si  $\rho < 1/(AN)$ . La fonction F est analytique dans ce disque et il en est donc de même pour f.

On trouve un résultat similaire dans [47, p. 187] et [48, p. 164]. Les équations de Mahler au sens strict méritent un traitement plus précis.

<span id="page-51-0"></span>**Théorème 6.** Soit  $f(z) = \sum_n f_n z^n \in \mathbb{C}[[z]]$  une série entière solution d'une équation de Mahler

$$c_0(z)f(z) + c_1(z)f(z^B) + \ldots + c_N(z)f(z^{B^N}) = b(z)$$

dans laquelle  $c_0, \ldots, c_N, b$  sont des polynômes et  $c_0 \neq 0$ .

Si  $c_0$  n'a pas de racines (autres que 0) dans le disque unité, alors f(z) a un rayon de convergence R au moins égal à 1.

Si le plus petit module des racines non nulles de  $c_0$  est  $r \in ]0,1[$ , alors la série entière f(z) a un rayon de convergence  $R \geq r$  et la fonction analytique f(z) se prolonge en une fonction f(z) méromorphe dans le disque unité. Cette fonction ne peut avoir comme pôles que les racines B-ièmes itérées,  $\zeta$ , des racines  $\alpha = \zeta^{B^{\ell}}$  de  $c_0$ . De plus l'ordre de  $\zeta$  comme pôle de f est inférieur à l'ordre de  $\alpha$  comme racine de  $c_0$ .

DÉMONSTRATION. Nous traitons seulement le cas 0 < r < 1. Le cas  $r \ge 1$  est plus simple et laissé au lecteur. La solution f(z) se décompose en

$$f(z) = \underline{f}(z) + z^{D-\delta_0+1}F(z),$$

avec les notations usuelles, et la partie haute F(z) vérifie

$$C_0(z)F(z) = E(z) + \sum_{k=1}^{N} z^{\lambda_k} C_k(z)F(z^{B^k}).$$

Rappelons que les  $\lambda_k$  sont supérieurs ou égaux à 1 et que les  $C_k$  ont une valuation nulle (pour être précis certains peuvent être nuls). En particulier

$$C_0(z) = \gamma \prod_{\alpha \in \mathcal{Z}} (1 - \alpha z)^{\nu_{\alpha}}$$

avec des notations évidentes.

Nous définissons une famille de polynômes  $(u_w)$  de valuation nulle et une famille d'entiers  $(n_w)$  indexées par les mots sur [1, N] en posant, si E(z) est de valuation  $\beta$  et  $E(z) = z^{\beta} \tilde{E}(z)$ ,

$$u_{\varepsilon}(z) = \tilde{E}(z),$$

$$u_{kw}(z) = C_k(z)u_w(z^{B^k}),$$
  
 $n_{\varepsilon} = \beta$ 

et

$$n_{kw} = \lambda_k + Bn_w$$
.

Ainsi la série F(z) vaut formellement

$$F(z) = \sum_{w \in [1,N]^*} \frac{z^{n_w} u_w(z)}{\prod_{j=0}^{|w|} C_0(z^{B^j})}.$$

Pour être corrects, il faut ajouter la convention suivante. Si  $C_k = 0$ , alors  $\lambda_k = +\infty$ ,  $u_{kw} = 0$ ,  $n_{kw} = +\infty$  et  $z^{+\infty} = 0$ .

Passons à l'aspect analytique. Soit A un majorant des polynômes  $\tilde{E}, C_1, \ldots, C_N$  sur le disque unité. Pour tout mot w et tout z dans le disque unité, les inégalités suivantes sont satisfaites

$$|u_w(z)| \le A^{|w|+1}$$

et

$$n_w \ge B^{|w|} - 1.$$

Il en résulte que pour tout entier  $\ell$  et tout z dans le disque unité

$$\left| \sum_{|w|=\ell} z^{n_w} u_w(z) \right| \le |z|^{B^{\ell}-1} A^{\ell+1} N^{\ell}.$$

D'autre part, si  $0 < \rho < r, d = \deg C_0$  et  $g = |\gamma|$ , les inégalités valables pour  $|z| \le \rho$  et w un mot de longueur  $\ell$ 

$$|1 - \alpha z| > 1 - \rho/r$$

 $(1/\alpha \text{ est une racine de } C_0),$ 

$$|C_0(z)| \ge g(1 - \rho/r)^d$$

et

$$\left| \prod_{j=0}^{|w|} C_0(z^{B^j}) \right| \ge g^{\ell+1} (1 - \rho/r)^{d(\ell+1)}$$

montrent que

$$\left| \frac{\sum_{|w|=\ell} z^{n_w} u_w(z)}{\prod_{j=0}^{|w|} C_0(z^{B^j})} \right| \le \rho^{B^{\ell}-1} N^{\ell} \left[ \frac{A}{g(1-\rho/r)} \right]^{\ell+1}.$$

Ainsi il y a convergence normale de cette série dans le disque  $\Delta(0, \rho)$  pour  $\rho < r$ , ce qui permet de définir une fonction analytique dans le disque ouvert  $\Delta_o(0, r)$  et la série entière a un rayon de convergence R au moins égal à r d'après les inégalités de Cauchy.

La fonction F se prolonge en une fonction méromorphe dans le disque  $\Delta_o(0, r^{1/B})$ . En effet son expression se scinde en

$$F(z) = E(z) + \frac{1}{C_0(z)} \sum_{w \in [1,N]^+} \frac{z^{n_w} u_w(z)}{\prod_{j=1}^{|w|} C_0(z^{B^j})}$$

et les majorations précédentes fournissent

$$\left| \frac{\sum_{|w|=\ell} z^{n_w} u_w(z)}{\prod_{j=1}^{|w|} C_0(z^{B^j})} \right| \le \rho^{B^{\ell} - 1} \frac{N^{\ell} (A/g)^{\ell+1}}{(1 - \rho/r^{1/B})^{\ell}}.$$

#### CHAPITRE 3. ÉQUATIONS DE MAHLER LINÉAIRES

L'hypothèse  $0 < \rho < r^{1/B}$  permet encore de conclure à la convergence normale et

$$\sum_{w \in [1,N]^+} \frac{z^{n_w} u_w(z)}{\prod_{j=1}^{|w|} C_0(z^{B^j})}$$

définit donc une fonction analytique dans le disque ouvert  $\Delta_a(0, r^{1/B})$ .

Par récurrence, on obtient le résultat annoncé.

#### <span id="page-53-0"></span>3.4 Étude dans les séries de Laurent

L'étude de l'équation

$$\sum_{k=0}^{N} c_k(z) f(\phi_k(z)) = b(z)$$

dans l'algèbre des séries de Laurent,  $\mathbb{K}((z))$ , se ramène au problème précédent. L'ensemble  $\mathcal{S}_{\nu}$  des solutions qui sont dans  $z^{-\nu}\mathbb{K}[[z]]$  est déterminé par l'équation  $(\mathcal{E}_{\nu})$ 

$$\sum_{k=0}^{N} c_k(z) z^{(\Omega - \omega_k)\nu} \Phi_k(z)^{-\nu} g(\phi_k(z)) = z^{\Omega \nu} b(z),$$

d'inconnue  $g = z^{\nu} f \in \mathbb{K}[[z]]$ , avec

$$\Omega = \max_{k=1,\cdots,N} \omega_k,$$

$$\phi_k(z) = z^{\omega_k} \Phi_k(z)$$
 et  $\Phi_k(0) \neq 0$ .

D'après l'étude faite dans  $\mathbb{K}[[z]]$ , chaque  $\mathcal{S}_{\nu}$  est vide ou un sous-espace affine de dimension finie de  $\mathbb{K}((z))$  et la suite des  $\mathcal{S}_{\nu}$  est croissante. Il est naturel de se demander si l'espace  $\mathcal{S}$  des solutions dans  $\mathbb{K}((z))$  est de dimension finie. Pour voir cela de plus près, nous posons

$$c_k(z) = z^{\delta_k}(\gamma_k + \gamma'_k z + \cdots),$$

$$\phi_k(z) = z^{\omega_k} (\lambda_k + \lambda_k' z + \cdots),$$

pour  $k = 1, \dots, N$  (les  $\gamma_k$  et les  $\lambda_k$  sont non nuls, quand ils existent). De plus  $\mu$  est la plus petite valeur des  $\delta_k$  pour les k qui réalisent  $\Omega$ , le maximum des  $\omega_\ell$ . En considérant le coefficient de  $z^{\mu}$  dans  $(\mathcal{E}_{\nu})$ , nous obtenons l'équation

$$\left[\sum_{k \in X_{\mu}} \gamma_k \lambda_k^{-\nu}\right] g_0 = 0.$$

 $\sin$ 

$$\nu > \max(\frac{\mu}{\Omega}, \frac{\mu - \delta_0}{\Omega - 1}).$$

Dans cette écriture  $X_i$  est l'ensemble des k de [1, N] tels que  $\omega_k = \Omega$  et  $\delta_k = i$ . Cette équation donne une condition suffisante pour que S soit de dimension finie : il suffit que

$$\sum_{k \in X_{\mu}} \gamma_k \lambda_k^{-\nu} \neq 0$$

<span id="page-53-1"></span>pour tous les entiers  $\nu$  sauf un nombre fini.

Proposition 16. Avec ces notations, si

$$\sum_{k \in X_{\mu}} \gamma_k \lambda_k^{-\nu} \neq 0$$

pour tous les entiers  $\nu > \nu_0 \ge \max(\frac{\mu}{\Omega}, \frac{\mu - \delta_0}{\Omega - 1})$ , l'ensemble des séries de Laurent solutions de

$$\sum_{k=0}^{N} c_k(z) f(\phi_k(z)) = b(z)$$

est de dimension finie (s'il est non vide) et dans  $z^{-\nu_0}\mathbb{K}[[z]]$ .

Pour les équations de Mahler au sens strict,  $X_{\mu}$  est le singleton  $\{N\}$  et la condition est facilement vérifiée.

**Théorème 7.** L'ensemble des solutions dans  $\mathbb{K}((z))$  d'une équation de Mahler d'ordre N est dans  $z^{-\nu_0}\mathbb{K}[[z]]$  avec  $\nu_0 = \lceil \max(\delta_N/B^N, (\delta_N - \delta_0)/(B^N - 1)) \rceil$  et de dimension finie, s'il n'est pas vide.

EXEMPLE 19 : La condition utilisée dans la proposition 16 est seulement suffisante et certainement pas nécessaire. Pour l'équation

$$f(z) + f(z^2) + f(-z^2) = 0,$$

l'équation transformée par

$$f(z) = z^{-\nu} q(z)$$

est

$$z^{\nu}g(z) + g(z^{2}) + (-1)^{\nu}g(-z^{2}) = 0.$$

Ici  $\mu=0$  et en regardant les termes constants, nous voyons que  $g_0$  ne peut être différent de 0 que si

$$1 + (-1)^{\nu} = 0$$
,

c'est-à-dire si  $\nu$  est impair. Cela se produit bien pour une infinité d'entiers, mais en regardant le coefficient de  $z^{\nu}$  avec  $\nu$  impair, nous trouvons  $g_0 = 0$ . Ainsi toutes les solutions sont des séries formelles et donc la série nulle.

La condition obtenue peut être raffinée en considérant le coefficient de  $z^{\mu+1}$ ; nous trouvons, si  $\nu > \max(\frac{\mu+1}{O}, \frac{\mu+1-\delta_0}{O-1})$ , l'équation

$$\left[ \sum_{k \in X_{\mu}} \left( \gamma_k' - \nu \gamma_k \frac{\lambda_k'}{\lambda_k} \right) \lambda_k^{-\nu} + \sum_{k \in X_{\mu+1}} \gamma_k \lambda_k^{-\nu} \right] g_0 = 0.$$

Cela fournit des contraintes qui sont respectées dans l'exemple précédent.

#### <span id="page-54-0"></span>3.5 Solutions rationnelles

Nous avons vu comme obtenir avec une précision donnée les solutions formelles d'une équation de Mahler, mais il est bien plus tentant de déterminer des solutions sous forme close. Par exemple, nous aimerions pouvoir reconnaître que l'équation

$$zf(z) - (1+z)f(z^2) + (1-z^4)f(z^4) = 0$$

#### CHAPITRE 3. ÉQUATIONS DE MAHLER LINÉAIRES

#### Algorithme solution\_rationnelle

Entrée : une équation de Mahler  $c_0(z)f(z) + c_1(z)f(z^B) + \cdots + c_N(z)f(z^{B^N}) = b(z)$  dans laquelle  $c_0, \ldots, c_N$  et b sont des polynômes;

Sortie : les solutions rationnelles de l'équation ou échec ;

- 1. appeler  $s_0$  l'ordre de 0 comme racine de  $c_N$  et  $r_0$  la partie entière de  $s_0/[B^{N-1}(B-1)]$ ;
- 2. déterminer les racines  $\zeta$  de  $c_N$ , qui sont à une distance au moins égale à N d'un B-cycle et poser  $\alpha = \zeta^{B^N}$ ;
- 3. pour chacun des  $\alpha$  précédents, appeler  $r_{\alpha}$  le minimum des ordres de multiplicité (comme racine de  $c_N$ ) des  $\zeta$  qui ont fourni ce  $\alpha$ ;
- 4. transformer l'équation en posant  $f(z) = \frac{p(z)}{z^{r_0} \prod_{\alpha} (z \alpha)^{r_\alpha}}$ ;
- 5. si  $C_0(z)p(z) + C_1(z)p(z^B) + \ldots + C_N(z)p(z^{B^N}) = E(z)$  est l'équation transformée (dans laquelle  $C_0, \ldots, C_N$  et E sont des polynômes), poser  $n_k = \deg C_k$  pour  $k = 0, \ldots, N$  et  $n = \deg E$ , puis appeler  $\mu$  le maximum des  $n_k$  et de n et enfin r la partie entière de  $[\mu n_N]/[B^{N-1}(B-1)]$ ;
- 6. poser  $p(z) = \sum_{\ell=0}^{r} p_{\ell} z^{\ell}$  et reporter dans l'équation transformée, ce qui fournit un système linéaire en les  $p_{\ell}$ ;
- 7. si ce système admet pour solution  $(p_0, \ldots, p_r)$ , renvoyer  $f(z) = \frac{p(z)}{z^{r_0} \prod_{\alpha} (z \alpha)^{r_{\alpha}}}$ , sinon renvoyer échec;

fin.

#### <span id="page-55-0"></span>FIGURE 3.4

L'algorithme solution\_rationnelle détermine les éventuelles solutions rationnelles d'une équation de Mahler.

admet pour solutions la fraction rationnelle  $\frac{1}{1-z} = \prod_{k \geq 0} \left(1+z^{2^k}\right)$  ainsi que la fonction de Thue-

Morse 
$$\mu(z) = \prod_{k \ge 0} (1 - z^{2^k}).$$

Une équation de Mahler.

$$c_0(z)f(z) + c_1(z)f(z^B) + \dots + c_N(z)f(z^{B^N}) = b(z),$$

ne peut avoir de solutions rationnelles que si b(z) est une fraction rationnelle et en multipliant par un dénominateur commun aux  $c_k$  et b, on peut supposer que b est un polynôme.

La discussion va porter sur les pôles d'une solution rationnelle f et nous supposons donc que le corps de référence est algébriquement clos et de caractéristique nulle ou première avec B. Plus généralement on peut utiliser les facteurs irréductibles du dénominateur d'une solution.

Si 0 est pôle d'ordre r de f, il est pôle d'ordre au plus  $rB^{N-1}$  de

$$c_0(z)f(z) + c_1(z)f(z^B) + \dots + c_{N-1}f(z^{B^{N-1}}) - b(z).$$

Par ailleurs, si  $c_N$  admet 0 comme racine d'ordre  $s \ge 0$ , alors 0 est pôle d'ordre  $rB^N - s$  de  $c_N(z)f(z^{B^N})$ . Cette remarque fournit l'inégalité

$$rB^{N-1}(B-1) \le s.$$

Cherchons maintenant les pôles non nuls. Si f admet  $\alpha \neq 0$  comme pôle, alors  $f(z^B)$  admet comme pôles les racines B-ièmes de  $\alpha$ , dont nous notons l'ensemble  $\alpha^{1/B}$  par commodité. Parmi ces racines B-ièmes, il y en a au moins B-1 qui n'appartiennent pas à un cycle (cf. page 14) et qui sont donc à une distance au moins égale à 1 d'un cycle. De la même façon  $f(z^{B^2})$  admet comme pôles les éléments de  $\alpha^{1/B^2}$  et parmi ceux-ci il y en a au moins B(B-1) qui sont à une distance au moins égale à 2 d'un cycle. En continuant ainsi nous voyons que  $f(z^{B^N})$  admet comme pôles les éléments de  $\alpha^{1/B^N}$ , qui comporte entre autres  $B^{N-1}(B-1)$  éléments à une distance au moins égale à N d'un cycle. Ces  $B^{N-1}(B-1)$  nombres ne sont pas pôles de

$$c_0(z)f(z) + c_1(z)f(z^B) + \dots + c_{N-1}f(z^{B^{N-1}}) - b(z),$$

ce qui signifie qu'ils figurent parmi les zéros de  $c_N$ . Plus précisément si  $\alpha$  est pôle d'ordre r de f, ces éléments sont des zéros d'ordre au moins r de  $c_N$ . Autrement dit, nous considérons les zéros,  $\zeta$ , de  $c_N$  qui sont à une distance au moins égale à N d'un cycle puis les  $\zeta^{B^N}$ ; ce sont les éventuels pôles  $\alpha$  non nuls de f et l'ordre de  $\alpha$  est inférieur à tous les ordres (comme racine de  $c_N$ ) des  $\zeta$  qui fournissent  $\alpha$ . De plus  $\alpha$  ne peut être pôle que si toutes les  $B^{N-1}(B-1)$  racines  $B^N$ -ièmes dont nous parlions plus haut sont racines de  $c_N$ .

Ayant trouvé les pôles possibles de f ainsi qu'un majorant de leur ordre de multiplicité et donc un dénominateur possible q, il reste à déterminer un numérateur p=qf. Nous substituons cette écriture dans l'équation, ce qui donne une équation pour p. Il faut chercher les solutions polynomiales d'une équation de Mahler à second membre polynôme. Pour cela le changement de p en p en p possible parce que les deux substitutions par p et p et p commutent, conduit à chercher une solution rationnelle n'ayant que p pour pôle. Ce qui précède permet de majorer l'ordre de ce pôle c'est-à-dire le degré de p. Finalement le problème se ramène à la résolution d'un système linéaire fini

Récapitulons ce que nous avons obtenu en un algorithme (cf. figure 3.4). Il faut remarquer que le point 2. est assez coûteux, puisqu'il suppose de vérifier que les  $\zeta$ ,  $\zeta^B$ , ...,  $\zeta^{B^{N-1}}$  ne sont pas dans un cycle et ceci se voit par des calculs de pgcd où interviennent des polynômes cyclotomiques.

**Proposition 17.** L'algorithme solution\_rationnelle fournit les éventuelles solutions rationnelles d'une équation de Mahler linéaire sur un corps algébriquement clos de caractéristique nulle ou première avec B.

EXEMPLE 20 : Soit  $\mathcal{A}$  un alphabet de m lettres. Un palindrome est un mot sur  $\mathcal{A}$  de longueur au moins 2 et égal à son miroir (comme ESOPERESTEETSEREPOSE ou AMANAPLANACANALPANAMA) et un palindrome sans préfixe est un palindrome qui n'admet pas de palindrome comme préfixe strict. En prenant  $\mathcal{A} = \{a, b, c\}$  et à permutation près des trois lettres, les palindromes sans préfixe sont aa, aba, abba, abba, abcba,  $\dots$ 

Notons  $\pi_{m,n}$  le nombre de palindromes sans préfixe sur un alphabet de m lettres et de longueur n et

$$P_m(z) = \sum_{n \ge 2} \pi_{m,n} z^n$$

la série génératrice associée. Il est évident que  $P_1(z)=z^2$  et il est bien connu que  $\pi_{2,n}=2$  pour  $n\geq 2$ , car les palindromes sans préfixe sont de la forme  $ab\cdots ba$  si l'alphabet a deux lettres ; ainsi

$$P_2(z) = \frac{2z^2}{1-z}.$$

#### CHAPITRE 3. ÉQUATIONS DE MAHLER LINÉAIRES

D'autre part [9],  $P_m$  vérifie l'équation de Mahler

$$z(1 - mz^{2})P_{m}(z) + (1 + z)P_{m}(z^{2}) = mz^{3}(1 + mz).$$

La résolution par itération fournit

$$P_m(z) = m \sum_{k>0} (-1)^k z^{2^k+1} \frac{1-z^{2^k}}{1-z} \frac{1+mz^{2^k}}{(1-mz^2)(1-mz^4)\cdots(1-mz^{2^{k+1}})}$$

et en particulier pour m=1 et m=2 (en simplifiant respectivement par  $z^2$  et  $2z^2$ ) les jolies formules

$$1 = \sum_{k>0} (-1)^k z^{2^k + 1} \frac{1 - z^{2^k}}{1 - z} \frac{1 + z^{2^k}}{(1 - z^2)(1 - z^4) \cdots (1 - z^{2^{k+1}})},$$

$$\frac{1}{1-z} = \sum_{k>0} (-1)^k z^{2^k - 1} \frac{1 - z^{2^k}}{1-z} \frac{1 + 2z^{2^k}}{(1 - 2z^2)(1 - 2z^4) \cdots (1 - 2z^{2^{k+1}})}.$$

Il est naturel de se demander si les  $P_m(z)$  avec  $m \ge 3$  sont rationnelles. D'après notre étude les éventuels pôles de  $P_m$  sont les carrés des racines de 1+z, le coefficient de  $P_m(z^2)$ , autrement dit 1. Nous transformons donc l'équation fonctionnelle

$$z(1 - mz^{2})f(z) + (1 + z)f(z^{2}) = mz^{3}(1 + mz)$$

en posant  $f(z) = \frac{p(z)}{1-z}$ , ce qui donne

$$z(1 - mz^{2})p(z) + p(z^{2}) = mz^{3}(1 + mz)(1 - z).$$

Ensuite nous changeons z en 1/z et  $\tilde{p}(z)=p(1/z)$  doit satisfaire l'équation

$$z^{2}(z^{2} - m)\tilde{p}(z) + z^{5}\tilde{p}(z^{2}) = m(z + m)(z - 1).$$

Nous constatons que  $\tilde{p}$  admet 0 comme pôle d'ordre au plus 3, c'est-à-dire que p est un polynôme de degré au plus 3. Posant  $p(z) = p_3 z^3 + p_2 z^2 + p_1 z + p_0$ , nous obtenons le système

$$\begin{cases}
p_0 &= 0 \\
p_0 &= 0 \\
2p_1 &= 0 \\
p_2 - mp_0 &= m \\
p_2 + p_3 - mp_1 &= -m + m^2 \\
-mp_2 &= -m^2 \\
-mp_3 + p_3 &= 0
\end{cases}$$

qui se récrit

$$\begin{cases}
p_0 = 0 \\
p_1 = 0 \\
p_2 = m \\
p_3 = m(m-2) \\
(m-1)p_3 = 0.
\end{cases}$$

Ce système n'a de solutions que pour m=0, 1 ou 2. Pour m=0, nous obtenons la solution nulle; pour m=1, nous trouvons  $p(z)=z^2-z^3$  et  $f(z)=P_1(z)$ ; pour m=2, nous avons  $p(z)=2z^2$  et  $f(z)=P_2(z)$ . Ainsi  $P_m(z)$  n'est pas rationnelle pour  $m\geq 3$ .

Cette technique peut être intéressante même s'il n'y a pas de solution rationnelle.

Exemple 21 : R. Graham, D. Knuth et O. Patashnik [\[38,](#page-229-7) p. 79] proposent la relation de r´ecurrence, li´ee au coˆut du tri par fusion dans le cas le pire :

$$f_1 = 0,$$
  
 $f_n = f_{\lceil n/2 \rceil} + f_{\lfloor n/2 \rfloor} + n - 1 \text{ pour } n > 1.$ 

La s´erie g´en´eratrice associ´ee `a cette suite v´erifie

$$z(1-z)^{2}f(z) - (1-z^{2})^{2}f(z^{2}) = z^{3}$$

et un ´eventuel pˆole de <sup>f</sup> est 1 avec l'ordre 2. Posant <sup>f</sup>(z) = <sup>g</sup>(z) (1 − z) 2 , nous obtenons l'´equation

$$zg(z) - g(z^2) = z^3,$$

qui n'admet pas de solution polynomiale, mais se r´esout en

$$g(z) = \lambda z + \sum_{k \ge 0} z^{2^k + 1}.$$

L'examen des premi`eres valeurs donne λ = 0 et donc

$$f(z) = \frac{z}{(1-z)^2} \sum_{k \ge 0} z^{2^k}.$$

Il en r´esulte que (fn) s'obtient en sommant deux fois la suite qui vaut 1 sur les nombres 2<sup>k</sup> + 1 et 0 sur les autres. Ainsi [\[38,](#page-229-7) p. 496]

$$f_n = \sum_{k=1}^n \lceil \lg k \rceil = n \lceil \lg n \rceil - \operatorname{ceil}_2(n) + 1,$$

en notant ceil2(n) la puissance de 2 imm´ediatement sup´erieure `a n, c'est-`a-dire 2<sup>d</sup>lgn<sup>e</sup> .

#### <span id="page-58-0"></span>3.6 Solutions produits

A cˆot´e des solutions rationnelles, il est naturel de chercher des solutions closes sous forme d'un ` produit infini

$$\prod_{k\geq 0} R(z^{B^k}),$$

o`u R(z) est une fraction rationnelle. Une fois de plus la m´ethode consiste `a raisonner sur les facteurs irr´eductibles des fractions et nous prenons comme corps de r´ef´erence le corps des nombres rationnels. On peut aussi utiliser un corps alg´ebriquement clos. Le point important est de savoir quels sont les polynˆomes irr´eductibles φ(z) qui divisent leur transform´e φ(z <sup>B</sup>).

#### <span id="page-58-1"></span>3.6.1 Produit sous forme normale

Comme le lecteur l'a d´ej`a compris, notre cheval de Troie consiste `a compter les multiplicit´es des z´eros et des pˆoles des fractions rationnelles rencontr´ees, ou plus g´en´eralement les multiplicit´es des facteurs irr´eductibles. Pour que ceci soit possible, il est n´ecessaire de standardiser l'´ecriture d'un produit de fractions rationnelles.

#### CHAPITRE 3. EQUATIONS DE MAHLER LIN ´ EAIRES ´

#### Algorithme forme quasi normale

Entr´ee : deux fractions rationnelles r(z) et R(z) (R(0) = 1) et un entier B ≥ 2 ;

Sortie : une ´ecriture quasi normale s(z) Y k≥0 S(z B<sup>k</sup> ) de r(z) Y k≥0 R(z B<sup>k</sup> ) ;

- 1. d´ecomposer en facteurs irr´eductibles r(z) et R(z) ;
- 2. extraire les polynˆomes cyclotomiques Φa(z) o`u a est premier avec B ;
- 3. simplifier respectivement r(z) et R(z) par les puissances convenables s(z) et S(z) de Φa(z) et Y k≥0 Φa(z B<sup>k</sup> ) ;
- 4. tant que r(z) et R(z) ne sont pas ´egaux `a 1, faire
  - (a) si un facteur φ(z) de r(z) est un descendant d'un facteur Φ(z) de R(z), int´egrer `a s(z) ce facteur et ses ancˆetres dans la lign´ee entre φ(z) et Φ(z) et augmenter S(z) des fils de Φ(z) autre que celui qui est ancˆetre de φ(z) ; simplifier r(z) et R(z) de tous les facteurs transf´er´es dans s(z) et S(z) ;
  - (b) si un facteur Ψ(z) de R(z) est un descendant d'un facteur Φ(z) de R(z), placer les ancˆetres de Ψ(z) dans s(z) et les fils de ceux-ci dans S(z) ; simplifier r(z) et R(z) de tous les facteurs transf´er´es dans s(z) et S(z) ;
- 5. renvoyer l'´ecriture s(z) Y k≥0 S(z B<sup>k</sup> ) ;

fin.

#### <span id="page-59-0"></span>Figure 3.5

L'algorithme forme quasi normale permet de g´erer les facteurs irr´eductibles d'un produit infini mahl´erien.

Exemple 22 : La fraction

$$R(z) = \frac{1 - 9z}{1 - 3z}$$

fournit le produit infini

$$\prod_{k\geq 0} R(z^{2^k}) = \frac{1-9z}{1-3z} \frac{1-9z^2}{1-3z^2} \frac{1-9z^4}{1-3z^4} \dots,$$

qui se r´ecrit

$$(1 - 9z) \prod_{k \ge 0} \left( 1 + 3z^{2^k} \right)$$

`a cause de la factorisation 1 − 9z <sup>2</sup> = (1 − 3z)(1 + 3z).

Cet exemple montre qu'il ne suffit pas de consid´erer des produits Y k≥0 R(z B<sup>k</sup> ) et il est de plus naturel d'introduire d'embl´ee des s(z) Y k≥0 S(z B<sup>k</sup> ) avec s(z) et S(z) rationnelles.

D´efinition 19. Soient s(z) et S(z) deux fractions rationnelles, dont la seconde v´erifie S(0) = 1. Le produit s(z) Y k≥0 S(z B<sup>k</sup> ) est sous forme quasi-normale si les fractions s(z), S(z), S(z <sup>B</sup>), . . . n'ont pas de facteurs communs deux `a deux.

.

Le comportement vis-`a-vis de l'application z 7→ z <sup>B</sup> fait distinguer deux types de facteurs irr´eductibles dans Q [z] : les polynˆomes cyclotomiques Φa(z) o`u a est premier avec B et les autres polynˆomes irr´eductibles.

Pour les premiers, ils ne peuvent figurer dans un R(z B<sup>k</sup> ), avec k ≥ 1, que dans le cas o`u ils sont pr´esents dans R(z). Ils g´en`erent alors diff´erents facteurs dans les R(z B<sup>k</sup> ), facile `a expliciter (cf. page ). Nous mettons `a part tous ces facteurs cyclotomiques et nous ne travaillons plus qu'avec les autres. Pour ceux-ci, l'id´ee est de d´ecaler les facteurs dans les produits, de fa¸con `a ce qu'un facteur irr´eductible apparaisse dans exactement un R(z B<sup>k</sup> ).

Exemple 23 : Comme

$$1 + 4z^4 = (1 + 2z + 2z^2)(1 - 2z + 2z^2),$$

le produit

$$\left[ (1+4z)(1+2z+2z^2) \right] \left[ (1+4z^2)(1+2z^2+2z^4) \right] \left[ (1+4z^4)(1+2z^4+2z^8) \right] \left[ (1+4z^8)(1+2z^8+2z^{16}) \right] \dots$$

se r´ecrit

$$\left\{ (1+4z)(1+4z^2) \right\} \times \\ \left\{ \left[ (1+2z+2z^2)^2(1-2z+2z^2) \right] \left[ (1+2z^2+2z^4)^2(1-2z^2+2z^4) \right] \left[ (1+2z^4+2z^8)^2(1-2z^4+2z^8) \right] \dots \right\}$$

Il faut aussi tenir compte des facteurs de la fraction rationnelle r(z) et si un mˆeme facteur apparaˆıt dans r(z) et dans un R(z B<sup>k</sup> ), nous modifions r(z) et R(z) pour que ce facteur ne figure plus que dans r(z).

Exemple 24 : Nous changeons

$${1+2z}$$
  ${[1+8z] [1+8z^3] [1+8z^9] ...}$ 

en

$$\left\{(1+2z)^2(1+8z)\right\}\left\{\left[(1+2z^3)(1-2z+4z^2)\right]\left[(1+2z^9)(1-2z^3+4z^6)\right]\ldots\right\}$$

parce que

$$1 + 8z^3 = (1 + 2z)(1 - 2z + 4z^2).$$

Ainsi 1 + 2z n'apparaˆıt que dans r(z).

Les conditions que nous venons d'indiquer n'assurent pas l'unicit´e de l'´ecriture car il est toujours possible de rejeter plus de facteurs de R(z) vers r(z).

Exemple 25 : L'´egalit´e

$$\Phi_6(z^2) = \Phi_{12}(z)\Phi_{36}(z)$$

permet de donner deux formes quasi-normales pour le produit

$$\prod_{k\geq 0} \Phi_6(z^{2^k}) = \Phi_6(z) \prod_{k\geq 0} \Phi_{12}(z^{2^k}) \Phi_{36}(z^{2^k}).$$

Nous aboutissons `a l'algorithme forme quasi normale (cf. figure [3.5\)](#page-59-0), dans lequel, rappelons le, les fils d'un facteur irr´eductible φ(z) sont les facteurs irr´eductibles de φ(z <sup>B</sup>) et plus g´en´eralement les descendants de φ(z) sont les fils et les descendants des fils de φ(z).

Proposition 18. L'algorithme forme quasi normale fournit une expression s(z) Y k≥0 S(z B<sup>k</sup> ) dans

laquelle tous les termes du produit, s(z), S(z), S(z <sup>B</sup>), . . ., n'ont aucun facteur commun deux `a deux, c'est-`a-dire un produit sous forme quasi-normale.

#### <span id="page-61-0"></span>3.6.2 Solution sous forme de produit

Revenons `a la recherche des produits infinis Y k≥0 R(z B<sup>k</sup> ) solutions d'une ´equation de Mahler

$$c_0(z)f(z) + \dots + c_N(z)f(z^{B^N}) = 0.$$

Bien entendu R est une fraction rationnelle de Q (z) v´erifiant R(0) = 1 et N est strictement plus grand que 1. Nous pouvons supposer que le produit a ´et´e mis sous la forme normale s(z) Y k≥0 S(z B<sup>k</sup> ),

ce qui signifie que les fractions s(z), S(z), S(z <sup>B</sup>), etc n'ont pas de facteurs communs deux `a deux. Cependant nous allons faire l'hypoth`ese suppl´ementaire que s = 1 parce que le cas o`u s(z <sup>B</sup>) et S(z) ont des facteurs communs pose probl`eme.

L'´equation obtenue en rempla¸cant f(z) par Y k≥0 S(z B<sup>k</sup> ),

$$c_0(z)S(z)S(z^B)\dots S(z^{B^{N-1}}) + c_1(z)S(z^B)\dots S(z^{B^{N-1}}) + \dots + c_{N-1}(z)S(z^{B^{N-1}}) + c_N(z) = 0,$$

montre que les z´eros de S(z BN−<sup>1</sup> ) sont des z´eros de c<sup>N</sup> (z), autrement dit les facteurs irr´eductibles de S(z BN−<sup>1</sup> ) affect´es d'un exposant (strictement) positif apparaissent dans c<sup>N</sup> (z) avec un exposant positif ou nul. Nous cherchons donc les facteurs irr´eductibles de c<sup>N</sup> (z) ; nous conservons ceux qui ont un exposant positif puis nous remontons jusqu'`a l'ancˆetre de rang N −1 de ceux-ci. Si dans cette recherche nous butons `a un rang strictement plus petit que N − 1 sur un polynˆome cyclotomique Φa, o`u a est premier avec B, nous abandonnons ce facteur. Nous retenons tous les ancˆetres obtenus et nous leur affectons la plus petite des multiplicit´es des descendants qui les ont fait trouver. Les facteurs irr´eductibles de S(z) affect´es d'une multiplicit´e positive sont `a prendre parmi ceux-ci avec une multiplicit´e inf´erieure `a celle que nous venons de leur affecter.

Nous avons ainsi les num´erateurs possibles de S(z). Choisissons l'un d'entre eux n(z) et posons S = n/d, en supposant n et d premier entre eux. Il reste `a d´eterminer d. Pour cela nous reportons cette ´ecriture dans l'´equation pr´ec´edente, ce qui donne

$$c_0(z)n(z)n(z^B)\cdots n(z^{B^{N-1}})+c_1(z)d(z)n(z^B)\cdots n(z^{B^{N-1}})+\cdots +c_N(z)d(z)d(z^B)\cdots d(z^{B^{N-1}})=0.$$

D'apr`es cette ´egalit´e, d(z) divise c0(z) parce que d est premier avec n, mais aussi parce que nous sommes partis d'une forme quasi-normale, ce qui fait que d est premier avec n(z <sup>B</sup>), . . . , n(z BN−<sup>1</sup> ). Nous extrayons donc les facteurs irr´eductibles de c0(z) premiers avec n(z) et nous testons toutes les possibilit´es. Nous obtenons ainsi tous les produits, sans partie rationnelle s(z), solutions de l'´equation (cf. figure [3.6\)](#page-62-0).

Proposition 19. L'algorithme solution produit fournit toutes les solutions produits d'une ´equation de Mahler homog`ene

$$c_0(z)f(z) + \dots + c_N(z)f(z^{B^N}) = 0,$$

qui admettent une forme quasi-normale Y k≥0 S(z B<sup>k</sup> ).

Exemple 26 : Prenons l'´equation d'ordre N = 2

$$zf(z) - (1+z)f(z^{2}) + (1-z^{4})f(z^{4}) = 0.$$

#### Algorithme solution produit

Entr´ee : une ´equation de Mahler homog`ene c0(z)f(z) + · · · + c<sup>N</sup> (z)f(z B<sup>N</sup> ) = 0 ;

Sortie : les solutions produits qui admettent une forme quasi-normale Y k≥0 S(z B<sup>k</sup> ) ;

- 1. appliquer N −1 fois graeffe<sup>B</sup> `a partir de c<sup>N</sup> (z), en ´eliminant les polynˆomes cyclotomiques Φa(z) rencontr´es si a est premier avec B ;
- 2. affecter les facteurs irr´eductibles φ(z) du polynˆome obtenu du plus plus exposant positif k tel que φ k (z BN−<sup>1</sup> ) divise c<sup>N</sup> (z) ;
- 3. pour chaque diviseur n(z) du produit des φ k (z) trouv´es en 2., pour chaque diviseur Y d(z) de c0(z)/pgcd(c0(z), n(z)), tester si le produit infini k≥0 n(z B<sup>k</sup> )/d(z B<sup>k</sup> ) est solution de l'´equation propos´ee ;
- 4. renvoyer les ´eventuelles solutions ;

fin.

#### <span id="page-62-0"></span>Figure 3.6

L'algorithme solution produit permet de trouver des produits infinis solutions d'une ´equation de Mahler.

Pour ce qui est du d´enomimateur d, il vaut n´ecessairement 1 car c0(z) = z ne nous fournit pas de facteur irr´eductible (nous ne consid´erons jamais que les facteurs φ tels que φ(0) = 1). Pour le num´erateur nous regardons les facteurs de c2(z) = 1 − z 4 , c'est-`a-dire Φ1, Φ<sup>2</sup> et Φ4. Nous ´eliminons Φ<sup>1</sup> qui n'a pas de p`ere. Il nous reste `a consid´erer Φ1, p`ere de Φ2, et Φ2, p`ere de Φ4, chacun avec la multiplicit´e 1. Nous avons donc `a tester Φ1, Φ<sup>2</sup> et Φ1Φ2. Seuls Φ<sup>1</sup> et Φ<sup>2</sup> conviennent et ils nous fournissent respectivement la fonction de Thue-Morse

$$\mu(z) = \prod_{k \ge 0} \left( 1 - z^{2^k} \right)$$

et

$$\frac{1}{1-z} = \prod_{k \ge 0} \left( 1 + z^{2^k} \right).$$

Exemple 27 : Le produit infini Y k≥0 (1 − 3z 2 k )(1 − 9z 2 k ) est solution de l'´equation

$$(1+5z)f(z) - (1+3z)(1-10z+45z^2)f(z^2) + 48z^2(1+3z)(1-3z)(1-3z^2)f(z^4) = 0$$

mais sa forme normale est (1 − 9z) Y k≥0 (1 − 3z 2 k ) 2 (1 + 3z 2 k ) et l'algorithme ne s'applique pas. Essayons

cependant. L'´equation est d'ordre 2 et les p`eres des facteurs de c2(z) = 48z 2 (1 + 3z)(1 − 3z)(1 − 3z 2 ) sont 1 − 9z et 1 − 3z. D'autre part c0(z) = 1 + 5z nous fournit un facteur possible pour le d´enominateur. Nous devons tester comme S(z) les huit fractions

$$\frac{(1-3z)^{\alpha}(1-9z)^{\beta}}{(1+5z)^{\gamma}},$$

o`u 0 ≤ α, β, γ ≤ 1. Nous obtenons ainsi exactement une solution : celle que nous connaissions. L'algorithme fonctionne donc, bien que ses conditions d'application ne soient pas r´eunies.

#### <span id="page-63-0"></span>3.6.3 La m´ethode de r´eduction de Kuczma

M. Kuczma [\[47,](#page-229-4) pp. 259–261] pr´esente une m´ethode de r´eduction de l'ordre pour une ´equation de Mahler

$$c_0(z)f(z) + \ldots + c_N(z)f(z^{B^N}) = b(z)$$

qui revient `a factoriser `a droite l'op´erateur

$$P(z, M) = c_0(z) + c_1(z)M \dots + c_N(z)M^N$$

par un op´erateur du premier ordre M − λ(z), c'est-`a-dire `a trouver λ(z) rationnel tel que

$$P(z, M) = Q(z, M)(M - \lambda(z)).$$

L'existence de cette factorisation est ´equivalente au fait que le produit infini

$$\prod_{k \ge 0} \frac{1}{\lambda(z^{B^k})}$$

annule l'op´erateur P(z, M). Puisque nous savons d´eterminer des solutions produits d'une ´equation de Mahler qui admettent une forme quasi-normale

$$\prod_{k\geq 0} S(z^{B^k}),$$

nous pouvons appliquer cette m´ethode et obtenir certaines factorisations.

Proposition 20. Il existe un algorithme pour d´eterminer les facteurs (`a droite) du premier degr´e M − λ(z) d'un op´erateur P(z, M) ∈ Q(z)[M], qui ont la propri´et´e que les λ(z B<sup>k</sup> ) n'ont pas de facteurs communs deux `a deux.

Exemple 28 : Reprenons, avec B = 2, l'op´erateur

$$P(z,M) = (1+5z) - (1+3z)(1-10z+45z^2)M + 48z^2(1+3z)(1-3z)(1-3z^2)M^2.$$

Nous avons vu au paragraphe pr´ec´edent qu'il s'annulait sur Y k≥0 (1 − 3z 2 k )(1 − 9z 2 k ). Cela signifie que P(z, M)

est divisible par M − 1 (1 − 3z)(1 − 9z) .

Pr´ecis´ement nous avons l'´egalit´e

$$P(z,M) = \left[48z^2M - (1+5z)\right] \left[ (1-3z)(1-9z)M - 1 \right]$$

et, par exemple, la r´esolution de l'´equation

$$(1+5z)f(z) - (1+3z)(1-10z+45z^2)f(z^2) + 48z^2(1+3z)(1-3z)(1-3z^2)f(z^4) = z^2$$

se scinde en la r´esolution des deux ´equations

$$-(1+5z)g(z) + 48z^2g(z^2) = z^2,$$
  
-f(z) + (1-3z)(1-9z)f(z^2) = g(z).

#### <span id="page-64-0"></span>3.6.4 Produits ´evanescents

L'identit´e d'Euler

$$\frac{1}{1-z} = \prod_{k \ge 0} (1+z^{2^k})$$

montre que le travail de r´eduction qui nous a amen´e `a la notion de forme quasi-normale n'est pas termin´e et nous allons maintenant chercher les fractions rationnelles qui s'´ecrivent sous la forme d'un produit infini.

D´efinition 20. Le produit Y k≥0 R(z B<sup>k</sup> ), dans lequel R(z) est une fraction rationnelle telle que R(0) =

1, est dit ´evanescent s'il se r´eduit `a une fraction rationnelle.

Remarquons tout de suite qu'il existe une infinit´e de telles formules : il suffit de prendre les polynˆomes cyclotomiques Φa(z), o`u a est premier avec B. En effet la factorisation

$$\Phi_a(z^B) = \prod_{d|B} \Phi_{da}(z),$$

fournit

$$\Phi_a(z^B) = \phi(z)\Phi_a(z)$$

si l'on pose

$$\phi(z) = \prod_{d|B,d\neq 1} \Phi_{da}(z)$$

et donc le produit ´evanescent

$$\Phi_a(z) = \prod_{k \ge 0} \frac{1}{\phi(z^{B^k})}.$$

Exemple 29 : L'´egalit´e

$$\Phi_3(z^2) = \Phi_3(z)\Phi_6(z)$$

donne le produit ´evanescent

$$\Phi_3(z) = \prod_{k \ge 0} \frac{1}{\Phi_6(z^{2^k})}$$

c'est-`a-dire

$$1 + z + z^2 = \prod_{k \ge 0} \frac{1}{1 - z^{2^k} + z^{2 \cdot 2^k}}.$$

Avec a = 5 et B = 6, nous obtenons l'identit´e

$$1 + z + z^{2} + z^{3} + z^{4} = \prod_{k \ge 0} \frac{1}{\phi(z^{6^{k}})},$$

si

$$\phi(z) = (1 - z + z^2 - z^3 + z^4)(1 - z + z^3 - z^4 + z^5 - z^7 + z^8)(1 + z - z^3 - z^4 - z^5 + z^7 + z^8).$$

Th´eor`eme 8. Il n'y a essentiellement pas d'autres produits ´evanescents que les

$$\Phi_a(z) = \prod_{k \ge 0} \frac{1}{\psi_a(z^{B^k})},$$

o`u a est premier avec B et ψ<sup>a</sup> = Y d|B,d6=1 Φda.

#### CHAPITRE 3. ÉQUATIONS DE MAHLER LINÉAIRES

Figure 3.7

Les relations de parenté, dans le cas où B=6, entre les facteurs de  $R=\Phi_{10}\Phi_{15}^2\Phi_{20}^2\Phi_{30}^2\Phi_{45}\Phi_{60}^2$ .

DÉMONSTRATION. Si une fraction rationnelle R(z) définit un produit infini  $\prod_{k\geq 0} R\left(z^{B^k}\right)$  qui est lui-même

une fraction rationnelle  $\rho(z)$  alors  $R(z) = \rho(z)/\rho(z^B)$  et le problème est donc de caractériser les produits infinis pour lesquels la fraction rationnelle est un quotient  $\rho(z)/\rho(z^B)$ . Considérons un facteur irréductible  $\phi(z)$  de  $\rho(z)$  affecté de l'exposant  $\nu$ .

Si  $\phi$  est un polynôme cyclotomique  $\Phi_a$ , où a est premier avec B, il apparaît dans  $\rho(z)/\rho(z^B)$  un  $\left[\Phi_a \prod_{d|B} \Phi_{da}^{-1}\right]^{\nu}$  c'est-à-dire le produit de tous les fils de  $\Phi_a$  affectés du même exposant.

Si  $\phi$  n'est pas de ce type, il figure dans  $\rho(z)/\rho(z^B)$  un  $\phi^{\nu}\phi_1^{-\nu}\ldots\phi_\ell^{-\nu}$ , en notant  $\phi_1,\ldots,\phi_\ell$  les fils de  $\phi$ . Cependant ces  $\phi_i$  sont illusoires et hormis le premier ils se simplifient tous dans le produit infini. D'ailleurs l'application de l'algorithme forme\_quasi\_normale ferait disparaître ce  $\phi$  de R(z) et le ferait apparaître dans la fraction rationnelle qui est en tête de l'écriture quasi-normale.

L'algorithme forme\_quasi\_normale, appliqué à un produit donne une factorisation dans laquelle il suffit d'identifier les facteurs non cyclotomiques d'une part et de voir si d'autre part les facteurs cyclotomiques se regroupent correctement pour conclure à son évanescence.

Exemple 30 : Il est immédiat que

$$\prod_{k \ge 0} \frac{(1 - 3z^{2^k})(1 + 3z^{4 \cdot 2^k})}{1 - 9z^{2^k}} = \frac{1}{(1 - 9z)(1 + 3z)}.$$

Exemple 31 : Avec B = 6 et

$$R = \Phi_{10}\Phi_{15}^2\Phi_{20}^2\Phi_{30}^2\Phi_{45}\Phi_{60}^2\Phi_{90}\Phi_{180}$$

une forme quasi\_normale est

$$\Phi_{10}\Phi_{15}^2\Phi_{30}^2\prod_{k\geq 0}\left[\Phi_{20}\Phi_{60}\Phi_{45}\Phi_{90}\Phi_{180}\right]^3\left(z^{6^k}\right).$$

Comme tous les fils de  $\Phi_{10}$ ,  $\Phi_{15}$  et  $\Phi_{30}$  apparaissent élevés au cube, nous remplaçons cette expression par

$$\frac{\Phi_{10}\Phi_{15}^2\Phi_{30}^2}{\Phi_{10}^3\Phi_{15}^3\Phi_{30}^3} \prod_{k\geq 0} \left[\Phi_{10}\Phi_{15}\Phi_{30}\right]^3 \left(z^{6^k}\right).$$

#### 3.6. SOLUTIONS PRODUITS

Le terme entre crochets est bien un T convenable, puisqu'il vaut  $\Phi_5(z^6)/\Phi_5(z)$  et le produit se réduit à

$$\frac{1}{\Phi_{10}^2\Phi_{15}\Phi_{30}}\,\frac{1}{\Phi_5^3} = \frac{1}{\Phi_5^3\Phi_{10}^2\Phi_{15}\Phi_{30}}.$$

# <span id="page-68-0"></span>Deuxième partie Aspect automatique

Les s´eries B-r´eguli`eres sont un havre de paix dans la jungle des s´eries mahl´eriennes. La donn´ee de deux matrices carr´ees A<sup>0</sup> et A1, d'une matrice ligne λ et d'une matrice colonne γ suffit `a d´eterminer une suite 2-r´eguli`ere. Si n est un entier naturel de d´eveloppement binaire ` · · · 10, le produit λA` · · · A1A<sup>0</sup> γ est la valeur de la suite pour l'entier n. Cette d´efinition fait tout de suite penser aux s´eries reconnaissables usuelles en th´eorie des langages formels. La ressemblance n'est pas fortuite et les s´eries B-r´eguli`eres leurs correspondent exactement. La traduction utilise la num´eration en base B, qui fait passer d'un entier `a un mot sur l'alphabet constitu´e des chiffres 0, 1, . . . , B − 1. Nous disposons ainsi de toutes les techniques li´ees aux s´eries rationnelles non commutatives : repr´esentation lin´eaire, rang, matrice de Hankel, r´ecurrence, etc. Qui plus est cette interpr´etation des s´eries rationnelles a le m´erite d'ˆetre fid`ele contrairement `a l'image commutative qui fait perdre beaucoup d'information. Les s´eries B-r´eguli`eres sont omnipr´esentes non seulement pour tout ce qui touche `a la repr´esentation des entiers en base B, mais aussi dans les algorithmes du type diviser pour r´egner. Ce dernier point de vue fournit quantit´e d'exemples et en montre l'int´erˆet pratique.

Le premier chapitre de cette partie, le chapitre 4, est vou´e `a la traduction des propri´et´es des s´eries rationnelles et fait retrouver les r´esultats d'Allouche et Shallit [\[6\]](#page-228-9). Ces deux auteurs avaient d´ej`a signal´e le lien entre s´eries rationnelles et s´eries B-r´eguli`eres, mais notre insistance `a le valoriser nous semble pr´esenter sous un jour nouveau les s´eries B-r´eguli`eres. Les s´eries B-r´eguli`eres forment un ensemble clos par les lois usuelles, satisfont des r´ecurrences simples, que l'on obtient ais´ement par leur matrice de Hankel, sont facilement calculables par leurs repr´esentations lin´eaires, bref pr´esentent un agr´eable formalisme alg´ebrique.

Les deux chapitres suivants, 5 et 6, sont consacr´es `a la g´en´eralisation du th´eor`eme de Christol, Kamae, Mend`es France et Rauzy. Ces quatre auteurs ont montr´e [\[18\]](#page-228-10) que les suites q-automatiques `a valeurs dans le corps fini F<sup>q</sup> ont pour s´eries g´en´eratrices les s´eries formelles alg´ebriques sur le corps des fractions rationnelles, Fq(z). Les suites B-automatiques ne sont rien d'autre que les suites Br´eguli`eres qui ne prennent qu'un nombre fini de valeurs et l'extension est donc naturelle. Cependant l'utilisation des s´eries alg´ebriques joue sur le fait qu'une s´erie formelle f(z) `a coefficients dans F<sup>q</sup> v´erifie f(z q ) = f(z) q et les ´equations que nous devons consid´erer dans le cas B-r´egulier ne sont plus alg´ebriques mais mahl´eriennes.

Les s´eries B-r´eguli`eres `a coefficients dans un corps v´erifient une ´equation de Mahler. Ce r´esultat n'est pas surprenant car la m´ethode employ´ee pour les s´eries automatiques s'adapte directement aux s´eries r´eguli`eres. Cependant elle est ici effective et fournit souvent l'´equation mahl´erienne minimale v´erifi´ee par la s´erie. L'introduction d'une classe d'op´erateurs rationnels qui sert d'interm´ediaire entre les s´eries rationnelles et les s´eries r´eguli`eres permet de donner une seconde d´emonstration, dans l'esprit des s´eries rationnelles. L'arithm´etique du chapitre 2 montre que ces op´erateurs ont une ´ecriture fractionnaire et le d´enominateur d'une telle fraction fournit imm´ediatement une ´equation de Mahler pour la s´erie r´eguli`ere associ´ee.

Le dernier chapitre de cette partie, le chapitre 6, donne des conditions suffisantes pour qu'une s´erie mahl´erienne soit B-r´eguli`ere. On rencontre d'abord un cas facile dans lequel la condition essentielle est imm´ediatement v´erifi´ee. Son importance pratique, en particulier dans l'´etude des r´ecurrences diviser pour r´egner, fait que nous l'´etendons en une version vectorielle de fa¸con `a pouvoir traiter les d´efinitions par cas. L'´etude de produits infinis mahl´eriens fait passer de ce cas simple `a un crit`ere g´en´eral, qui s'adapte `a diff´erentes situations. D'abord le th´eor`eme de Christol, Kamae, Mend`es France et Rauzy se transforme en un ´enonc´e o`u la caract´eristique du corps divise la base de num´eration mais ne lui est plus n´ecessairement ´egale. Ensuite un crit`ere pour les anneaux d'entiers r´eduits suivant un certain module permet d'atteindre le r´esultat dont la constatation empirique fut `a l'origine de toute cette partie : la suite du nombre de partitions binaires r´eduite modulo une

puissance de 2 est 2-automatique. Enfin un crit`ere valable dans un corps alg´ebriquement clos permet d'´etudier des r´ecurrences diviser pour r´egner ou des suites li´ees aux probl`emes de num´eration, qui ne ressortissent pas au cas facile, que nous avons d'abord signal´e.

## <span id="page-72-0"></span>Chapitre 4

## S´eries B-r´eguli`eres

Les s´eries B-r´eguli`eres sont la traduction des s´eries rationnelles via la num´eration en base B et ceci est le point de d´epart de ce chapitre. Les notions classiques sur les s´eries rationnelles sont ensuite adapt´ees `a cette nouvelle situation. Les repr´esentations lin´eaires sont ici li´ees aux op´erateurs de section, qui sont les op´erateurs fondamentaux. La notion de rang, `a travers l'utilisation des matrices de Hankel, permet d'obtenir des repr´esentations minimales et de v´erifier de fa¸con automatique l'´egalit´e de deux s´eries r´eguli`eres. Les propri´et´es de clˆoture, les r´ecurrences ou les propri´et´es des coefficients, avec la notion de condens´ee analogue `a la densit´e des langages formels, font cerner la nature des s´eries B-r´eguli`eres. Les nombreux exemples et les m´ethodes de calcul, souvent effectives, ´eclairent leur champ d'application. Il est clair que l'on peut continuer la traduction mais cela ne pr´esente pas de difficult´e et le lecteur n'aura aucun mal `a poursuivre de lui-mˆeme.

#### <span id="page-72-1"></span>4.1 D´efinition

La mise en place de la notion de s´erie B-r´eguli`ere n´ecessite le rappel de quelques notations classiques en th´eorie des langages. Les scalaires appartiennent ici `a un anneau commutatif A au lieu d'un demi-anneau, comme on le suppose usuellement. Si X est un alphabet, c'est-`a-dire un ensemble fini, AhhX ii (resp. AhX i) d´esigne suivant l'usage l'alg`ebre des s´eries formelles (resp. des polynˆomes) en les ind´etermin´ees non commutatives x ∈ X `a coefficients dans l'anneau commutatif A. Le support d'une s´erie S,

$$S = \sum_{w \in \mathcal{X}^*} (S, w) w,$$

est l'ensemble des mots w pour lesquels le coefficient (S, w) est non nul.

L'alphabet utilis´e, X , est l'ensemble des chiffres en base B , un entier sup´erieur ou ´egal `a 2, c'est-`a-dire {x0, · · · , xB−1}. En outre X<sup>+</sup> est l'ensemble {x1, · · · , xB−1} des chiffres non nuls et ε est le mot vide. Il faut pr´eciser que x<sup>r</sup> correspond au chiffre r dans l'´ecriture en base B des entiers. Nous ne diff´erencions ces deux objets que dans un souci de clart´e. Si cela ne cr´ee pas d'ambigu¨ıt´e, on utilisera aussi le chiffre r au lieu de xr. Comme cette ´ecriture a une grande importance pour la suite, il faut encore introduire quelques d´efinitions.

D´efinition 21. Si n est un entier naturel, son ´ecriture en base B est not´ee n˜, les chiffres de poids faible ´etant `a droite. Au nombre 0 correspond le mot vide ε.

Si w ∈ X <sup>∗</sup> s'´ecrit r<sup>N</sup> · · · r0, sa valeur est

$$\bar{w} = r_N B^N + \dots + r_1 B + r_0.$$

Sa longueur est not´ee |w|.

<span id="page-73-1"></span>D´efinition 22. Le logarithme de base B de l'entier n > 0 est log<sup>B</sup> n et

$$\lambda_B(n) = \begin{cases} 1 + \lfloor \log_B n \rfloor & \text{si } n > 0 \\ 0 & \text{si } n = 0 \end{cases}$$

repr´esente la longueur de la repr´esentation de n en base B. Si B = 2 nous utilisons lg = log<sup>2</sup> .

La longueur du mot ˜n est donc λB(n), que nous noterons plutˆot λ(n) si cela ne prˆete pas `a confusion.

Rappelons bri`evement la d´efinition des s´eries rationnelles. Les op´erations rationnelles de AhhX ii sont les trois lois (addition, produit de Cauchy, produit externe) qui donnent `a AhhX ii sa stucture de A-alg`ebre associative unif`ere, augment´ees de l'´etoile ou quasi-inverse. Une partie de AhhX ii est rationnellement close si elle est close pour les op´erations rationnelles, o`u le rˆole de la division est jou´e par le quasi-inverse. Une intersection de parties rationnellement closes ´etant rationnellement close, un argument classique de fermeture permet de d´efinir la notion de clˆoture rationnelle. Pour toutes les propri´et´es des s´eries rationnelles nous renvoyons `a [\[13\]](#page-228-1) et [\[63\]](#page-230-12).

D´efinition 23. Les s´eries rationnelles sont les ´el´ements de la clˆoture rationnelle de AhX i, not´ee ArathhX ii.

Le passage des entiers `a leur ´ecriture en base B s'´etend lin´eairement et fait correspondre les s´eries B-r´eguli`eres [\[6\]](#page-228-9) aux s´eries rationnelles.

Exemple 32 : La s´erie de Fredholm X k≥0 z 2 k correspond ainsi `a la s´erie rationnelle x1x ∗ <sup>0</sup> = X k≥0 x1x k 0 , en utilisant la num´eration binaire.

D´efinition 24. Une s´erie formelle f(z) = X +∞ n=0 f<sup>n</sup> z n `a coefficients dans A est B-r´eguli`ere si la s´erie `a support dans ε + X+X ∗

$$S = \sum_{n=0}^{+\infty} f_n \, \tilde{n}$$

est rationnelle. Nous dirons aussi que la suite (fn) est B-r´eguli`ere. La s´erie rationnelle S est alors la s´erie associ´ee `a la s´erie f(z).

Plus rigoureusement il faudrait ´ecrire s´erie (A, B)-r´eguli`ere car la notion d´epend de l'anneau utilis´e. Nous ne le ferons que s'il y a un risque de confusion.

Il est clair que le passage de S `a f(z) est bijectif.

Proposition 21. Les s´eries B-r´eguli`eres forment un A-module isomorphe au A-module des s´eries rationnelles `a support dans ε + X+X ∗ .

#### <span id="page-73-0"></span>4.2 Repr´esentations lin´eaires

D'apr`es le th´eor`eme de Kleene-Sch¨utzenberger, une s´erie S ∈ AhhX ii est rationnelle si et seulement si elle est reconnaissable, c'est-`a-dire si et seulement s'il existe un entier N ≥ 1, un morphisme de mono¨ıdes

$$\mu: \mathcal{X}^* \longrightarrow M_N(\mathbb{A})$$

et deux matrices

$$\lambda \in M_{1,N}(\mathbb{A})$$
 et  $\gamma \in M_{N,1}(\mathbb{A})$ 

telles que pour tout mot w ∈ X <sup>∗</sup>

$$(S, w) = \lambda \mu(w) \gamma.$$

Un tel triplet (λ, µ, γ) est alors une repr´esentation lin´eaire de S.

La traduction de cette propri´et´e pour les s´eries B-r´eguli`eres donne l'´enonc´e suivant [\[6\]](#page-228-9).

Th´eor`eme 9. Une s´erie formelle f(z) ∈ A[[z]] est B-r´eguli`ere si et seulement s'il existe un entier N ≥ 1, B matrices carr´ees

$$A_0, A_1, \ldots, A_{B-1} \in M_N(\mathbb{A})$$

et deux matrices

$$\lambda \in M_{1,N}(\mathbb{A})$$
 et  $\gamma \in M_{N,1}(\mathbb{A})$ 

telles que pour tout entier n

$$f_n = \lambda A_{\epsilon_\ell} \cdots A_{\epsilon_1} A_{\epsilon_0} \gamma$$

si l'´ecriture en base B de n vaut

$$\tilde{n} = \epsilon_{\ell} \cdots \epsilon_1 \epsilon_0.$$

D´efinition 25. La donn´ee de N, A0, A1, . . . AB−1, λ et γ est une repr´esentation lin´eaire de la s´erie r´eguli`ere f(z). L'entier N est la dimension de cette repr´esentation.

<span id="page-74-0"></span>Exemple 33 : H.-K. Hwang et J.-M. Steyeart [\[43\]](#page-229-8) ont rencontr´e dans l'´etude des tas ( heaps ) la suite qui `a l'entier n, d'´ecriture binaire ˜n = 1` · · · 10, associe le nombre s<sup>n</sup> = 1` · · · 1<sup>0</sup> + 1` · · · <sup>1</sup> + · · · + 1`. Par exemple s<sup>100</sup> = 1100100 + 110010 + 11001 + 1100 + 110 + 11 = 100 + 50 + 25 + 12 + 6 + 3 = 196.

Si nous posons

$$A_0 = \begin{pmatrix} 0 & -2 & -2 & -4 \\ 1 & 3 & 2 & 4 \\ 0 & 0 & 1 & 0 \\ 0 & 0 & 0 & 1 \end{pmatrix}, \quad A_1 = \begin{pmatrix} 0 & 0 & 1 & 3 \\ 0 & 0 & -1 & -3 \\ 1 & 0 & -1/2 & -7/2 \\ 0 & 1 & 3/2 & 9/2 \end{pmatrix},$$

$$\lambda = \left( \begin{array}{cccc} 0 & 0 & 0 & 2 \end{array} \right), \quad \gamma = \left( \begin{array}{c} 1 \\ 0 \\ 0 \\ 0 \end{array} \right),$$

nous obtenons

$$A_1 A_1 A_0 A_0 A_1 A_0 A_0 = \begin{pmatrix} 70 & 142 & 143 & 289 \\ -70 & -142 & -143 & -289 \\ -97 & -197 & -395/2 & -797/2 \\ 98 & 198 & 397/2 & 799/2 \end{pmatrix}$$

et

$$\lambda A_1 A_1 A_0 A_0 A_1 A_0 A_0 \gamma = 196$$

ce qui est bien s100. Plus g´en´eralement cette suite est 2-r´eguli`ere et A0, A1, λ, γ en est une repr´esentation lin´eaire de dimension 4.

Rappelons comment apparaissent les repr´esentations lin´eaires des s´eries rationnelles [\[13\]](#page-228-1). Si u et w sont deux mots sur X , on d´efinit

$$wu^{-1} = \begin{cases} 0 & \text{si } u \text{ n'est pas suffixe de } w \\ v & \text{si } w = vu. \end{cases}$$

#### CHAPITRE 4. SÉRIES B-RÉGULIÈRES

Cette définition s'étend aux séries formelles et donne la division à droite par u,

$$Su^{-1} = \sum_{w \in \mathcal{X}^*} (S, wu) w,$$

qui est une opération à gauche, linéaire du monoïde  $\mathcal{X}^*$  sur le  $\mathbb{A}$ -module  $A\langle\langle\mathcal{X}\rangle\rangle$ . On montre alors qu'une série S est rationnelle si et seulement s'il existe un  $\mathbb{A}$ -module de type fini contenant S et stable par division à droite.

La traduction de cette propriété aux séries régulières est immédiate. En effet à la division par  $x_r$  correspond l'application qui aux entiers Bn + r associe n et efface les autres. L'extension aux séries formelles fait apparaître les opérateurs de B-section  $S_r$ , tels que

$$S_r f(z) = \sum_{n \ge 0} f_{Bn+r} z^n.$$

Ceux-ci fournissent une action linéaire du monoïde libre  $\mathcal{X}^*$  sur  $\mathbb{A}[[z]]$ . Nous obtenons ainsi une caractérisation des séries B-régulières.

<span id="page-75-0"></span>**Théorème 10** (Théorème de stabilité). Une série  $f \in \mathbb{A}[[z]]$  est B-régulière si et seulement s'il existe un  $\mathbb{A}$ -module de type fini contenant f(z) et stable par B-section.

À dire vrai le passage des opérateurs de division à droite aux opérateurs de section n'est pas tout à fait celui que nous venons d'énoncer. En effet l'opérateur de division à droite par  $x_0$  devrait fournir un opérateur de section  $S'_0$  défini par

$$S_0'f(z) = \sum_{n \ge 1} f_{Bn} z^n$$

et non

$$S_0 f(z) = \sum_{n>0} f_{Bn} z^n$$

car le mot vide ne se termine pas par  $x_0$ . Les deux opérateurs sont donc liés par la relation

$$S_0 = \delta_0 + S_0'$$

en notant  $\delta_0$  l'évaluation en 0. Cet à peu près ne change rien qualitativement car entre les deux familles d'opérateurs  $S_0, S_1, \ldots, S_{B-1}$  et  $S'_0, S_1, \ldots, S_{B-1}$  nous avons les relations

$$S_r \delta_0 = 0 \ (r \neq 0), \quad S_0' \delta_0 = \delta_0 S_0' = 0,$$

ce qui donne

$$S_0^{\ell} = \delta_0 + S_0^{\prime \ell}$$

et donc, pour  $r \neq 0$ ,

$$S_r S_0^{\ell} = S_r S_0^{\prime \ell}.$$

Ainsi le fait d'employer  $S_0$  au lieu de  $S'_0$  amène-t-il tout au plus à grossir un peu le module stable utilisé en y incluant les constantes. Bien que le théorème paraisse évident nous allons en donner une démonstration pour bien mettre en valeur le passage des séries rationnelles aux séries régulières. Celle-ci est calquée sur la démonstration que l'on donne pour les séries rationnelles [13, p. 18].

**Définition 26.** La notation  $S_r$  est étendue en posant  $S_w = S_{r_N} \cdots S_{r_0}$  si  $w = r_N \cdots r_0 \in \mathcal{X}^*$ . Nous dirons encore que les  $S_w$  sont des opérateurs de B-section.

Cette définition est correcte parce que  $S_{uv} = S_u S_v$ . Passons à la démonstration du théorème.

DÉMONSTRATION. Nous commençons par le sens facile de l'équivalence.

Soit  $f \in \mathbb{A}[[z]]$  une série B-régulière, dont la série rationnelle associée est S. D'après la propriété de stabilité des séries rationnelles, il existe un sous-module  $\mathcal{M}$  de type fini dans  $A\langle\langle\mathcal{X}\rangle\rangle$  contenant S et stable par les opérations  $x_r^{-1}$ . Or, dans le passage des séries à support dans  $\varepsilon + \mathcal{X}_+ \mathcal{X}^*$  aux séries formelles en z, l'opération de division à droite  $x_r^{-1}$  devient la multiplication à gauche par l'opérateur de B-section  $S_r$ , à l'exception de  $x_0^{-1}$  qui donne  $S_0' = S_0 - \delta_0$ , et l'ensemble des  $S_{r_k} \cdots S_{r_1} f(z)$  est dans le module de type fini  $\mathcal{M}' + \mathbb{A}$ , où  $\mathcal{M}'$  est l'image isomorphe de  $\mathcal{M}$ . Ainsi l'orbite de f est dans un sous-module de type fini de  $\mathbb{A}[[z]]$ .

Passons à la réciproque. Soit  $\mathcal{F}$  un sous-module de type fini de  $\mathbb{A}[[z]]$ , stable par l'action de  $\mathcal{X}^*$  et contenant une série f(z). Notons  $(e_t)_{t\in\mathcal{T}}$  une famille génératrice finie de  $\mathcal{F}$ ,

$$A_r = (\alpha_{r,t,u})_{(t,u)\in\mathcal{T}^2}$$

une matrice de l'opérateur de B-section  $S_r$  par rapport à cette famille génératrice, pour  $0 \le r < B$ . La série s'exprime comme une combinaison linéaire

$$f(z) = \sum_{t \in \mathcal{T}} e_t(z) \, \gamma_t$$

et nous considérons  $(\gamma_t)_{t\in\mathcal{T}}$  comme une matrice colonne. Introduisons les matrices  $\Xi$  et  $\Xi_+$  à coefficients dans  $A\langle\mathcal{X}\rangle$ ,

$$\Xi = \sum_{0 \le r \le B} A_r x_r,$$

$$\Xi_{+} = \sum_{0 < r < B} A_r x_r$$

et la série

$$S = \sum_{n \ge 0} f_n \, \tilde{n}$$

associée à f(z). La notation étendue  $S_w$  pour les composés d'opérateurs de section permet d'écrire, pour  $t \in \mathcal{T}$  et n > 0,

$$[z^n]e_t = [z^0]S_{\tilde{n}}e_t = S_{\tilde{n}}e_t(0).$$

Si

$$\tilde{n} = r_N \cdots r_0,$$

nous avons

$$S_{\tilde{n}}e_t = \sum_{u} \sum_{u_0} \cdots \sum_{u_{N-1}} \alpha_{r_N, u, u_{N-1}} \cdots \alpha_{r_1, u_1, u_0} \alpha_{r_0, u_0, t} e_u$$

et

$$S_{\tilde{n}}e_t(0)\,\tilde{n} = \sum_{u} \sum_{u_0} \cdots \sum_{u_{N-1}} \alpha_{r_N,u,u_{N-1}} \, r_N \, \cdots \, \alpha_{r_1,u_1,u_0} \, r_1 \, \alpha_{r_0,u_0,t} \, r_0 \, e_u(0)$$

donc

$$[z^n]e_t \, \tilde{n} = \sum_u e_u(0) \, (\Xi_+ \Xi^N)_{u,t} \,,$$

le  $\Xi_+$  apparaissant parce que le chiffre de poids le plus fort  $r_N$  est non nul. Nous avons, en sommant sur n (sans oublier 0),

$$\sum_{n} [z^{n}] e_{t}(z) \, \tilde{n} = \sum_{u} e_{u}(0) \, (I + \Xi_{+} \Xi^{*})_{u,t} \,,$$

#### CHAPITRE 4. SERIES ´ B-REGULI ´ ERES `

si I d´esigne la matrice identique. En appelant λ le vecteur ligne (eu(0))u∈T , nous concluons que

$$S = \lambda \left( I + \Xi_{+} \Xi^{*} \right) \gamma.$$

D'apr`es les propri´et´es de l'´etoile d'une matrice [\[13,](#page-228-1) p. 23], la matrice Ξ+Ξ <sup>∗</sup> a ses coefficients dans ArathhX ii et la s´erie S est donc rationnelle. Il en r´esulte que la s´erie f(z) est B-r´eguli`ere.

La d´emonstration fournit une repr´esentation lin´eaire de la s´erie S rationnelle associ´ee `a la s´erie B-r´eguli`ere f(z).

Corollaire 9. Soit f(z) une s´erie r´eguli`ere et (et)t∈T une famille g´en´eratrice finie d'un module stable par section, contenant f(z). Si A<sup>r</sup> est une matrice de l'op´erateur de section S<sup>r</sup> par rapport `a cette famille ; si les matrices Ξ et Ξ<sup>+</sup> sont d´efinies par

$$\Xi = \sum_{0 \le r < B} A_r x_r,$$

$$\Xi_+ = \sum_{0 < r < B} A_r x_r \; ;$$

si de plus γ est un vecteur colonne de coordonn´ees de f par rapport `a (et)t∈T et λ le vecteur ligne (et(0))t∈T , alors f(z) est associ´ee `a la s´erie rationnelle

$$S = \lambda \left( I + \Xi_{+} \Xi^{*} \right) \gamma.$$

Ce r´esultat permet de calculer une expression rationnelle de la s´erie rationnelle associ´ee `a une s´erie r´eguli`ere.

Exemple 34 : La s´erie `a coefficients dans Z

$$m_B(z) = \sum_{n \ge 0} r_B(n) z^n,$$

o`u rB(n) est la valeur du miroir de l'´ecriture B-aire de n, est B-r´eguli`ere [\[6\]](#page-228-9). Les ´egalit´es

$$r_B(Bn) = r_B(n)$$
  

$$r_B(Bn+r) = r_B(n) + B^{\lambda_B(n)}r \quad 0 < r < B,$$

am`enent `a introduire

$$\beta(z) = \sum_{n \ge 0} B^{\lambda_B(n)} z^n = 1 + \sum_{k \ge 0} z^{B^{k+1}} \frac{z^{B^k} - z^{B^{k+1}}}{1 - z}.$$

Cette s´erie est B-r´eguli`ere puisqu'elle correspond `a la s´erie rationnelle

$$\varepsilon + B\mathcal{X}_{+}(B\mathcal{X})^{*}$$
.

D'ailleurs S0β = 1 − B + Bβ et Srβ = Bβ pour tout r ∈ [0, B[. En utilisant la base (mB, β, 1) du Z-module engendr´ee par l'orbite de m<sup>B</sup> sous l'action de X ∗ , et en posant

$$\mathcal{X}' = \sum_{0 < r < B} r x_r,$$

les matrices d´efinies dans le corollaire valent

$$\Xi = \begin{pmatrix} \mathcal{X} & 0 & 0 \\ \mathcal{X}' & B\mathcal{X} & 0 \\ 0 & (1-B)x_0 & x_0 \end{pmatrix}, \quad \Xi_+ = \begin{pmatrix} \mathcal{X}_+ & 0 & 0 \\ \mathcal{X}' & B\mathcal{X}_+ & 0 \\ 0 & 0 & 0 \end{pmatrix},$$

$$\lambda = \begin{pmatrix} 0 & 1 & 1 \end{pmatrix}$$
 et  $\gamma = \begin{pmatrix} 1 \\ 0 \\ 0 \end{pmatrix}$ .

Tout ceci donne l'expression rationnelle

$$R_B = \mathcal{X}'\mathcal{X}^* + B\mathcal{X}_+(B\mathcal{X})^*\mathcal{X}'\mathcal{X}^*$$

pour la s´erie associ´ee `a mB(z).

<span id="page-78-0"></span>Exemple 35 : Imaginons un paquet de cartes num´erot´ees de 1 `a n et rang´ees dans l'ordre. Nous enlevons la premi`ere carte, nous mettons la seconde sous le paquet, nous enlevons la troisi`eme, nous mettons la quatri`eme carte sous le paquet, et ainsi de suite jusqu'`a ce qu'il ne reste plus qu'une carte. Le probl`eme de Josephus est la d´etermination du num´ero, jn, de cette derni`ere carte. A un petit changement de notation pr`es et avec un point de vue plus historique et macabre, il est pr´esent´e par Graham, Knuth et Patashnik dans [\[38,](#page-229-7) p. 8].

Il n'est pas difficile de voir que la suite (jn) satisfait `a la r´ecurrence

$$j_{2n} = 2 j_n$$
  $(n \ge 1),$   
 $j_{2n-1} = j_{2n} - 2$   $(n \ge 2).$ 

Cette r´ecurrence permet d'obtenir une expression explicite de j<sup>n</sup> :

$$j_n = 2n - 2^{\nu}$$
 si  $2^{\nu - 1} < n \le 2^{\nu}$ 

et la s´erie g´en´eratrice

$$j(z) = z + 2z^{2} + 2z^{3} + 4z^{4} + 2z^{5} + 4z^{6} + 6z^{7} + 8z^{8} + 2z^{9} + 4z^{10} + 6z^{11} + 8z^{12} + \cdots$$

Si nous introduisons les s´eries

$$\vartheta(z) = \frac{1}{1-z}, \qquad \epsilon(z) = \sum_{\nu \ge 0} 2^{\nu+1} z^{2^{\nu}},$$

nous obtenons les relations

$$S_0 j = 2 j,$$
  $S_0 \vartheta = \vartheta,$   $S_0 \epsilon = 2 \epsilon,$   $S_0 1 = 1,$   $S_1 j = 2 j + 2 \vartheta - \epsilon - 1,$   $S_1 \vartheta = \vartheta,$   $S_1 \epsilon = 2,$   $S_1 1 = 0,$ 

qui montrent que j(z) est (Z, 2)-r´eguli`ere. Les matrices associ´ees aux op´erateurs de section s'´ecrivent

$$A_0 = \begin{pmatrix} 2 & 0 & 0 & 0 \\ 0 & 1 & 0 & 0 \\ 0 & 0 & 2 & 0 \\ 0 & 0 & 0 & 1 \end{pmatrix}, \quad A_1 = \begin{pmatrix} 2 & 0 & 0 & 0 \\ 2 & 1 & 0 & 0 \\ -1 & 0 & 0 & 0 \\ -1 & 0 & 2 & 0 \end{pmatrix}.$$

Nous obtenons successivement

$$\Xi = x_0 A_0 + x_1 A_1 = \begin{pmatrix} 2x_0 + 2x_1 & 0 & 0 & 0\\ 2x_1 & x_0 + x_1 & 0 & 0\\ -x_1 & 0 & 2x_0 & 0\\ -x_1 & 0 & 2x_1 & x_0 \end{pmatrix},$$

$$\Xi_{+} = x_1 A_1 = \begin{pmatrix} 2x_1 & 0 & 0 & 0\\ 2x_1 & x_1 & 0 & 0\\ -x_1 & 0 & 0 & 0\\ -x_1 & 0 & 2x_1 & 0 \end{pmatrix},$$

$$\lambda = \left(\begin{array}{ccc} 0 & 1 & 0 & 1 \end{array}\right), \quad \gamma = \left(\begin{array}{c} 1 \\ 0 \\ 0 \\ 0 \end{array}\right)$$

et une expression rationnelle de la série associée à j(z),

$$J = \lambda (I + \Xi_{+}\Xi^{*})\gamma = (\varepsilon + 2x_{1} [\{x_{0} + x_{1}\}^{*} - (2x_{0})^{*}]) x_{1} (2\{x_{0} + x_{1}\})^{*}.$$

La série rationnelle associée à f(z) admet l'expression  $\lambda(I + \Xi_+\Xi^*)\gamma$  si  $\Xi = \sum_r A_r x_r$  et les  $A_r$  sont les matrices de la représentation linéaire que nous utilisons. Cette représentation linéaire correspond à la série  $\lambda \Xi^* \gamma$  et non à la série naturellement associée à f(z), parce que nous utilisons l'opérateur  $S_0$  au lieu de l'opérateur  $S_0'$ . En particulier cette série  $\lambda \Xi^* \gamma$  n'est généralement pas à support dans  $\varepsilon + \mathcal{X}_+ \mathcal{X}^*$ . Ainsi dans la représentation indiquée ci-dessus pour la suite de Josephus, le produit  $\lambda A_0 A_1 \gamma$  vaut 1 et non pas 0, comme on pourrait s'y attendre.

Pour définir une série B-régulière, il suffit de se donner arbitrairement des matrices  $A_0, A_1, \ldots, A_{B-1}, \lambda$  et  $\gamma$ , mais les représentations linéaires définies dans le corollaire précédent vérifient une condition de cohérence supplémentaire qui porte sur les matrices  $A_0$  et  $\lambda$ . Ce phénomène provient de la confusion entre l'entier 0, d'écriture le mot vide  $\varepsilon$ , et le chiffre 0.

**Proposition 22.** Soit  $A_0, A_1, \ldots, A_{B-1}, \lambda, \gamma$  une représentation linéaire d'une série B-régulière obtenue en application du corollaire précédent, alors

$$\lambda A_0 = \lambda$$
:

en particulier 1 est valeur propre de  $A_0$  si la série est non nulle.

Inversement la donnée d'une représentation linéaire  $A_0, A_1, \ldots, A_{B-1}, \lambda, \gamma$  satisfaisant la condition  $\lambda A_0 = \lambda$  définit une série B-régulière, pour laquelle les  $A_r$  s'interprètent comme des matrices des opérateurs de section par rapport à une famille  $(e_t(z))_{t \in \mathcal{T}}$  et  $\lambda_t = e_t(0)$ . Dans cette famille, la série  $e_t(z)$  est obtenue en utilisant la représentation  $A_0, A_1, \ldots, A_{B-1}, \lambda, \gamma(t)$  où  $\gamma(t)$  est le vecteur d'indice t de la base canonique de  $\mathbb{A}^{\mathcal{T}}$ .

DÉMONSTRATION. Introduisons les séries formelles B-régulières de représentation linéaire  $A_0, A_1, \ldots, A_{B-1}, \lambda, \gamma(j)$  pour  $j = 1 \ldots N$ , où  $\gamma(j)$  désigne le j-ième vecteur de la base canonique de  $\mathbb{A}^N$ . Avec cette notation les  $\lambda_j$  sont définis par  $\lambda_j = g_j(0)$  et vérifient

$$\lambda_j = S_0 g_j(0) = \sum_{i=1}^N A_0(i,j) g_i(0) = \sum_{i=1}^N A_0(i,j) \lambda_i,$$

ce qui s'écrit encore

$$\lambda A_0 = \lambda.$$

**Définition 27.** Une représentation linéaire  $A_0, A_1, \ldots, A_{B-1}, \lambda, \gamma$  d'une série B-régulière vérifiant  $\lambda A_0 = \lambda$  est dite standard. Dans la suite, seules des représentations linéaires standard seront utilisées.

La définition des séries B-régulières introduit une série rationnelle naturellement associée à une série B-régulière f(z), qui est disons  $S = \lambda(I + \Xi_+ \Xi^*)\gamma$ . Celle-ci a la propriété remarquable d'être à support dans  $\varepsilon + \mathcal{X}_+ \mathcal{X}^*$ . L'addition d'une série rationnelle quelconque à support dans  $x_0 \mathcal{X}^*$  procure une série rationnelle R qui coïncide avec S sur les écritures d'entiers et toute représentation linéaire de R fournit une représentation linéaire de f(z). Utiliser une représentation linéaire standard revient à imposer  $R = \lambda \Xi^* \gamma$ . En particulier le fait de mettre des 0 en tête des écritures en base R ne change pas la valeur associée car R, R0.

Exemple 36 : Allouche et Shallit [\[6,](#page-228-9) p. 192] consid`erent la suite 0, 1, 3, 4, 9, 10, 12, 13, 27, 28, 30, 31, 36, . . . d´efinie par ses deux premiers termes, le fait qu'elle est strictement croissante et la propri´et´e que trois termes quelconques ne sont pas en progression arithm´etique. Elle est 2-r´eguli`ere et admet la repr´esentation lin´eaire

$$A_0 = \begin{pmatrix} 9 & 24 \\ -2 & -5 \end{pmatrix}, \quad A_1 = \begin{pmatrix} 0 & -3 \\ 1 & 4 \end{pmatrix},$$
$$\lambda = \begin{pmatrix} 1 & 4 \end{pmatrix}, \quad \gamma = \begin{pmatrix} 4/3 \\ -1/3 \end{pmatrix}.$$

Elle admet d'ailleurs aussi la repr´esentation de dimension 3

$$A'_0 = \begin{pmatrix} 4 & 2 & 5 \\ -4 & 1 & 4 \\ 1 & 0 & 0 \end{pmatrix}, \quad A'_1 = \begin{pmatrix} 0 & 0 & -4 \\ 3 & 0 & 13 \\ 0 & 1 & 0 \end{pmatrix},$$
$$\lambda' = \begin{pmatrix} 0 & 1/3 & 4/3 \end{pmatrix}, \quad \gamma' = \begin{pmatrix} 2 \\ -4 \\ 1 \end{pmatrix}.$$

Ces deux repr´esentations sont standard.

Les s´eries r´eguli`eres apparaissent souvent dans des probl`emes o`u une structure est bris´ee en plusieurs morceaux de mˆeme taille, souvent en liaison avec l'´ecriture dans une base de num´eration. Ceci se traduit g´en´eralement par des relations de r´ecurrence qui font intervenir la partie enti`ere et l'on pourrait finir par croire que toute relation de ce type am`ene une s´erie r´eguli`ere. Il n'en est rien et nous allons illustrer ceci en consid´erant le probl`eme de Josephus avec un entier q ≥ 3, ce qui signifie que l'on sort les cartes de q en q (cf. page ).

Exemple 37 : Pour ´etudier la suite de (Jq(n)) dans le cas q ≥ 3, nous utiliserons le petit lemme suivant.

Lemme. Si (un) et (vn) sont deux suites d'entiers naturels telles que

$$u_n \underset{n \to +\infty}{\sim} C\rho^n$$
,  $v_n \underset{n \to +\infty}{\sim} C\rho^n/b$ ,

avec C un r´eel non entier, ρ un rationnel non entier strictement plus grand que 1 et b un entier naturel sup´erieur ou ´egal `a 2, alors il y a une infinit´e de termes de (vn) qui ne sont pas des termes de (un).

S'il n'en ´etait pas ainsi, nous aurions pour un certain entier relatif k et pour n assez grand l'´egalit´e u<sup>n</sup> = vn+k, car les deux suites sont strictement croissantes `a partir d'un certain rang. En passant aux ´equivalents cela donne

$$\rho^k = b$$

ce qui est absurde.

On sait [\[38,](#page-229-7) p. 8] que la suite de Josephus d'indice q peut ˆetre d´efinie par l'algorithme suivant.

1. D´efinir la suite (Dk) par

$$D_0 = 1$$
,  $D_k = \left\lceil \frac{q}{q-1} D_{k-1} \right\rceil$ .

2. D´eterminer le premier entier k tel que

$$D_k > (q-1)n.$$

3. Alors

$$J_q(n) = qn + 1 - D_k.$$

FIGURE 4.1

La suite de Josephus d'indice 3 n'est pas B-régulière pour tout entier B. En effet ses points de saut,  $s_k \sim 1,622 \, (3/2)^k$ , ne forment pas un ensemble invariant dans l'homothétie de rapport 1/B.

Evidemment pour étudier la B-régularité de  $J_q$ , il suffit d'étudier celle de la suite constante par intervalles D(n), qui est définie par

$$D(n) = D_k$$
 si  $D_{k-1} \le (q-1)n < D_k$ .

Les intervalles s'écrivent  $[s_{k-1} + 1, s_k]$  où  $s_k$  est la partie entière de  $D_k/(q-1)$ . Nous dirons que les  $s_k$  sont les points de saut. Odlyzko et Wilf [59] ont montré que

$$D_k \underset{k \to +\infty}{\sim} K(q) \left(\frac{q}{q-1}\right)^k$$

où K(q) est un certain réel strictement positif. En particulier K(3) vaut environ 1,622. Pour voir que la série génératrice D(z) de (D(n)) n'est pas B-régulière, il suffit de montrer que ses sections  $S^{\ell}_{B,0}D(z)$  sont linéairement indépendantes. Pour  $\ell=0,\,1\,\ldots$ , la section  $S^{\ell}_{B,0}D(z)$  a des points de saut qui se comportent comme

$$\frac{1}{B^{\ell}} \frac{K(q)}{q-1} \left( \frac{q}{q-1} \right)^k.$$

Grâce au petit lemme, deux sections ne peuvent avoir qu'un nombre fini de points de saut en commun, ce qui interdit une relation de dépendance linéaire pour cette famille.

#### <span id="page-81-0"></span>4.3 Matrices de Hankel

Une série S est rationnelle si elle appartient à un module de type fini stable sous l'action des opérateurs de division. Ceci équivaut à dire que sa matrice de Hankel H définie par

$$H_{u,v} = (S, uv) \quad (u, v \in \mathcal{X}^*)$$

est de rang fini, c'est-à-dire que la famille des vecteurs colonnes de H est contenue dans un sous-module de type fini de  $\mathbb{A}^{\mathcal{X}^*}$  [63, p. 25]. Comme les séries rationnelles qui nous intéressent sont

essentiellement `a support dans ε + X+X ∗ les lignes dont les indices u ne sont pas dans ce langage sont nulles et ceci conduit `a les n´egliger.

D´efinition 28. La B-matrice de Hankel d'une s´erie formelle f(z) est la matrice infinie H de type N × X <sup>∗</sup> d´efinie par

$$H_{n,w} = f_{B^k n + r} \quad (n \ge 0, \ w \in \mathcal{X}^*)$$

si w est un mot de longueur k et Bkn + r la valeur du mot nw˜ .

Les indices de lignes de cette matrice sont les entiers naturels et les indices de colonnes sont les mots sur X . Pour pouvoir ´ecrire cette matrice, nous ordonnons X ∗ suivant la longueur et l'ordre lexicographique pour les mots de mˆeme longueur.

D´efinition 29. L'ordre strict sur X ∗ est d´efini par u ≺ v si et seulement si |u| < |v| ou |u| = |v| et u ≺lex v.

Voici par exemple, avec B = 2, la sous-matrice obtenue en ne retenant que les lignes d'indice entre 0 et 7 et les colonnes d'indice entre ε et x1x1, ou ε et 11 si l'on pr´ef`ere.

$$\begin{pmatrix} f_0 & f_0 & f_1 & f_0 & f_1 & f_2 & f_3 \\ f_1 & f_2 & f_3 & f_4 & f_5 & f_6 & f_7 \\ f_2 & f_4 & f_5 & f_8 & f_9 & f_{10} & f_{11} \\ f_3 & f_6 & f_7 & f_{12} & f_{13} & f_{14} & f_{15} \\ f_4 & f_8 & f_9 & f_{16} & f_{17} & f_{18} & f_{19} \\ f_5 & f_{10} & f_{11} & f_{20} & f_{21} & f_{22} & f_{23} \\ f_6 & f_{12} & f_{13} & f_{24} & f_{25} & f_{26} & f_{27} \\ f_7 & f_{14} & f_{15} & f_{28} & f_{29} & f_{30} & f_{31} \end{pmatrix}$$

Les colonnes de H sont, dans l'ordre, (fn), (f2n), (f2n+1), (f4n), (f4n+1), (f4n+2), etc. On voit ´evidemment l'op´eration des entiers qui traduit la concat´enation des ´ecritures binaires. L'aspect un peu curieux et b`egue de la premi`ere ligne vient du choix que nous avons fait pour l'op´erateur de section d'indice 0.

Th´eor`eme 11. Une s´erie formelle f(z) est B-r´eguli`ere si et seulement si sa matrice de Hankel est de rang fini.

La matrice de Hankel d'une s´erie formelle f(z) n'est pas a priori sym´etrique comme la matrice de Hankel d'une s´erie S ∈ AhhX ii. La finitude du rang ´etant invariante par transposition, nous retrouvons le fait (bien connu pour les suites automatiques) qu'il est ´equivalent d'utiliser la lecture directe ou inverse pour ´etudier les s´eries r´eguli`eres. Autrement dit nous pouvons caract´eriser les s´eries r´eguli`eres par la propri´et´e suivante.

Proposition 23. Une s´erie f(z) est B-r´eguli`ere si et seulement si elle appartient `a un module de type fini stable par les op´erateurs

$$T_{B,k}: g(z) = \sum_{n\geq 1} g_n z^n \longmapsto \sum_{n\geq 1} g_{n+B^{\lambda(n)}k} z^n \quad (k\geq 0).$$

Corollaire 10. Si la s´erie f(z) est B-r´eguli`ere, il en est de mˆeme des s´eries TB,kf(z) (k ≥ 0).

D´efinition 30. Nous supposons que l'anneau de r´ef´erence est un corps K ou un anneau int`egre dont le corps des fractions est K. Le rang rg f d'une s´erie B-r´eguli`ere f(z) est la dimension du sous-espace vectoriel de K(z) engendr´e par les sections de f(z).

#### CHAPITRE 4. SÉRIES B-RÉGULIÈRES

Désormais l'anneau de référence est un corps  $\mathbb{K}$ . On sait que le rang de la matrice de Hankel d'une série rationnelle est alors la dimension minimale d'une représentation linéaire de la série, appelée aussi rang de la série [13, p. 35].

**Proposition 24.** Soit  $A_r$  ( $0 \le r < B$ ),  $\lambda$ ,  $\gamma$  une représentation linéaire standard de f(z),  $S = \lambda(I + \Xi_+\Xi^*)\gamma$  la série rationnelle associée à f(z) et  $R = \lambda\Xi^*\gamma$ . Alors le rang de f(z) est le rang de S ou encore le rang de S.

DÉMONSTRATION. Les trois séries f(z), S et R ont bien même rang, parce qu'on obtient la matrice de Hankel de S en adjoignant à celle de f(z) les lignes nulles indexées par les mots  $x_0w$ . Quant à celle de R, on fabrique la ligne d'indice  $x_0w$  en recopiant celle d'indice w.

**Proposition 25.** Le rang d'une série formelle régulière f(z) est la dimension minimale d'une représentation linéaire standard de la série ou encore le rang de sa matrice de Hankel. Une représentation linéaire standard de dimension le rang de la série est dite réduite.

Insistons sur le fait qu'il faut se limiter aux représentations standard, faute de quoi on ne contrôle pas les valeurs de la série rationnelle sur les mots qui ne sont pas des écritures d'entiers. En particulier, on peut donner des représentations non standard qui définissent des séries B-régulières dont le rang est supérieur à la dimension de la représentation.

<span id="page-83-0"></span>EXEMPLE 38 : Appelons  $\epsilon_k(n)$  le chiffre d'indice k de l'écriture en base B de l'entier n. La série génératrice de cette suite est la fraction rationnelle

$$\epsilon_k(z) = \frac{1 - z^{B^k}}{1 - z} \left[ \sum_{1 \le r < B} r z^{rB^k} \right] \frac{1}{1 - z^{B^{k+1}}}.$$

On voit tout de suite que

$$S_r \epsilon_k(z) = \epsilon_{k-1}(z)$$

si  $k \ge 1$  et  $0 \le r < B$ . D'autre part

$$S_r \epsilon_0(z) = \frac{r}{1 - z}$$

pour  $0 \le r < B$ . Le  $\mathbb{Z}$ -module stable par section engendré par  $\epsilon_k(z)$  admet donc pour base  $\epsilon_k(z)$ ,  $\epsilon_{k-1}(z)$ , ...,  $\epsilon_0(z)$  et 1/(1-z). Ainsi  $\epsilon_k(z)$  est de rang k+2.

EXEMPLE 39 : Les séries 2-régulières f(z) de rang 1 sont définies par la donnée de trois nombres  $f_0 \neq 0$ ,  $a_0$  et  $a_1$  et ont pour expression

$$f(z) = f_0 \sum_{n=0}^{+\infty} a_0^{|\tilde{n}|_0} a_1^{|\tilde{n}|_1} z^n = f_0 \left[ 1 + a_1 z + a_0 a_1 z^2 + a_1^2 z^3 + a_0^2 a_1 z^4 + a_0 a_1^2 z^5 + \cdots \right].$$

Un exemple typique de série de rang 1 est la série de Thue-Morse  $(f_0 = 1, a_0 = 1, a_1 = -1)$ .

EXEMPLE 40 : Toute suite périodique  $(a_k)$  de période T définit une série 2-régulière de rang au plus T par le produit infini

$$f(z) = \prod_{k>0} (1 + a_k z^{2^k}).$$

En effet tous les  $S_{\epsilon_{\ell}}S_{\epsilon_{\ell-1}}\cdots S_{\epsilon_1}f(z)$  sont proportionnels à  $(1+a_rz)\cdots (1+a_{T-1}z^{2^{T-r-1}})f(z^{2^{T-r}})$  si  $0\leq r< T$  et  $\ell\equiv r \bmod T$ .

Exemple 41 : La matrice de Hankel d'une série de la forme

$$f(z) = \prod_{k \ge 0} \left( 1 + a_k z^{2^k} \right)$$

a l'allure suivante

| 1 | 1             | 1             | $a_0$             | 1             | $a_0$             | $a_1$             | $a_0a_1$              | 1                 | $a_0$             |
|---|---------------|---------------|-------------------|---------------|-------------------|-------------------|-----------------------|-------------------|-------------------|
|   | $a_0$         | $a_1$         | $a_0a_1$          | $a_2$         | $a_0a_2$          | $a_1a_2$          | $a_0 a_1 a_2$         | $a_3$             | $a_0a_3$          |
|   | $a_1$         | $a_2$         | $a_0a_2$          | $a_3$         | $a_0a_3$          | $a_1a_3$          | $a_0 a_1 a_3$         | $a_4$             | $a_0a_4$          |
|   | $a_0a_1$      | $a_1a_2$      | $a_0 a_1 a_2$     | $a_2a_3$      | $a_0 a_2 a_3$     | $a_1 a_2 a_3$     | $a_0 a_1 a_2 a_3$     | $a_3a_4$          | $a_0 a_3 a_4$     |
|   | $a_2$         | $a_3$         | $a_0a_3$          | $a_4$         | $a_0a_4$          | $a_1a_4$          | $a_0 a_1 a_4$         | $a_5$             | $a_0a_5$          |
|   | $a_0a_2$      | $a_1a_3$      | $a_0 a_1 a_3$     | $a_2a_4$      | $a_0 a_2 a_4$     | $a_1 a_2 a_4$     | $a_0 a_1 a_2 a_4$     | $a_3a_5$          | $a_0 a_3 a_5$     |
|   | $a_1a_2$      | $a_2a_3$      | $a_0 a_2 a_3$     | $a_3a_4$      | $a_0 a_3 a_4$     | $a_1 a_3 a_4$     | $a_0 a_1 a_3 a_4$     | $a_4a_5$          | $a_0 a_4 a_5$     |
|   | $a_0 a_1 a_2$ | $a_1 a_2 a_3$ | $a_0 a_1 a_2 a_3$ | $a_2 a_3 a_4$ | $a_0 a_2 a_3 a_4$ | $a_1 a_2 a_3 a_4$ | $a_0 a_1 a_2 a_3 a_4$ | $a_3 a_4 a_5$     | $a_0 a_3 a_4 a_5$ |
|   | $a_3$         | $a_4$         | $a_0a_4$          | $a_5$         | $a_0a_5$          | $a_1a_5$          | $a_0 a_1 a_5$         | $a_6$             | $a_0a_6$          |
|   | $a_0a_3$      | $a_1a_4$      | $a_0 a_1 a_4$     | $a_2a_5$      | $a_0 a_2 a_5$     | $a_1 a_2 a_5$     | $a_0 a_1 a_2 a_5$     | $a_3a_6$          | $a_0 a_3 a_6$     |
|   | $a_1a_3$      | $a_2a_4$      | $a_0 a_2 a_4$     | $a_3a_5$      | $a_0 a_3 a_5$     | $a_1 a_3 a_5$     | $a_0 a_1 a_3 a_5$     | $a_4a_6$          | $a_0 a_4 a_6$     |
|   | $a_0 a_1 a_3$ | $a_1 a_2 a_4$ | $a_0 a_1 a_2 a_4$ | $a_2 a_3 a_5$ | $a_0 a_2 a_3 a_5$ | $a_1 a_2 a_3 a_5$ | $a_0 a_1 a_2 a_3 a_5$ | $a_3 a_4 a_6$     | $a_0 a_3 a_4 a_6$ |
|   | $a_2a_3$      | $a_3a_4$      | $a_0 a_3 a_4$     | $a_4a_5$      | $a_0 a_4 a_5$     | $a_1 a_4 a_5$     | $a_0 a_1 a_4 a_5$     | $a_5a_6$          | $a_0 a_5 a_6$     |
|   | $a_0 a_2 a_3$ | $a_1 a_3 a_4$ | $a_0 a_1 a_3 a_4$ | $a_2 a_4 a_5$ | $a_0 a_2 a_4 a_5$ | $a_1 a_2 a_4 a_5$ | $a_0 a_1 a_2 a_4 a_5$ | $a_{3}a_{5}a_{6}$ | $a_0 a_3 a_5 a_6$ |
|   | $a_1 a_2 a_3$ | $a_2 a_3 a_4$ | $a_0 a_2 a_3 a_4$ | $a_3 a_4 a_5$ | $a_0 a_3 a_4 a_5$ | $a_1 a_3 a_4 a_5$ | $a_0 a_1 a_3 a_4 a_5$ | $a_4 a_5 a_6$     | $a_0 a_4 a_5 a_6$ |

et la sous-matrice obtenue en ne conservant que les lignes et les colonnes dont les indices sont de la forme  $2^i$  et  $0^j = x_0^j$  respectivement n'est rien d'autre que la matrice de Hankel au sens classique,

$$\begin{pmatrix} a_0 & a_1 & a_2 & a_3 & \cdots \\ a_1 & a_2 & a_3 & a_4 & \\ a_2 & a_3 & a_4 & a_5 & \\ a_3 & a_4 & a_5 & a_6 & \\ \vdots & & & \end{pmatrix},$$

de la série

$$F(t) = \sum_{k>0} a_k t^k.$$

La 2-régularité de f(z) implique donc la rationalité de F(t). Cependant F(t) ne peut pas être une série rationnelle quelconque. Supposons en effet la suite  $(a_k)$  géométrique :  $a_k = a\rho^k$  (avec  $a \neq 0$ ). La série f(z) est alors donnée par

$$f(z) = \sum_{n>0} a^{\nu(n)} \rho^{\sigma(n)} z^n,$$

$$f(z) = 1 + az + arz^{2} + a^{2}rz^{3} + ar^{2}z^{4} + a^{2}r^{2}z^{5} + a^{2}r^{3}z^{6} + a^{3}r^{3}z^{7} + ar^{3}z^{8} + a^{2}r^{3}z^{9} + a^{2}r^{4}z^{10} + \cdots$$

en notant  $\nu(n)$  le nombre d'occurrence de 1 dans l'écriture binaire de n et  $\sigma(n)$  la somme  $\sum_i i\epsilon_i$  si  $n = \sum_i 2^i \epsilon_i$ . La matrice de Hankel est alors de la forme suivante,

$$\begin{pmatrix} 1 & 1 & a & 1 & a & a\rho & a^2\rho & 1 & a & a\rho & a^2\rho & a\rho^2 & a^2\rho^2 & a^2\rho^3 \\ a & a\rho & a^2\rho & a\rho^2 & a^2\rho^2 & a^2\rho^3 & a^3\rho^3 & a\rho^3 & a^2\rho^3 & a^2\rho^4 & a^3\rho^4 & a^2\rho^5 & a^3\rho^5 & a^3\rho^6 \\ a\rho & a\rho^2 & a^2\rho^2 & a\rho^3 & a^2\rho^3 & a^2\rho^4 & a^3\rho^4 & a\rho^4 & a^2\rho^4 & a^2\rho^5 & a^3\rho^5 & a^2\rho^6 & a^3\rho^6 & a^3\rho^7 \\ a^2\rho & a^2\rho^3 & a^3\rho^3 & a^2\rho^5 & a^3\rho^5 & a^3\rho^6 & a^4\rho^6 & a^2\rho^7 & a^3\rho^7 & a^3\rho^8 & a^4\rho^8 & a^3\rho^9 & a^4\rho^9 & a^4\rho^{10} \\ a\rho^2 & a\rho^3 & a^2\rho^3 & a\rho^4 & a^2\rho^4 & a^2\rho^5 & a^3\rho^5 & a\rho^5 & a^2\rho^6 & a^3\rho^6 & a^2\rho^7 & a^3\rho^7 & a^3\rho^8 \\ a^2\rho^2 & a^2\rho^4 & a^3\rho^4 & a^2\rho^6 & a^3\rho^6 & a^3\rho^7 & a^4\rho^7 & a^2\rho^8 & a^3\rho^8 & a^3\rho^9 & a^4\rho^9 & a^3\rho^{10} & a^4\rho^{10} & a^4\rho^{11} \\ a^2\rho^3 & a^2\rho^5 & a^3\rho^5 & a^2\rho^7 & a^3\rho^7 & a^3\rho^8 & a^4\rho^8 & a^2\rho^9 & a^3\rho^{10} & a^4\rho^{10} & a^3\rho^{11} & a^4\rho^{11} & a^4\rho^{12} \\ a^3\rho^3 & a^3\rho^6 & a^4\rho^6 & a^3\rho^9 & a^4\rho^9 & a^4\rho^{10} & a^5\rho^{10} & a^3\rho^{12} & a^4\rho^{13} & a^5\rho^{13} & a^4\rho^{14} & a^5\rho^{14} & a^5\rho^{15} \end{pmatrix}.$$

#### CHAPITRE 4. SÉRIES B-RÉGULIÈRES

Si la série est 2-régulière, le mineur d'indices  $0, 1, 3, \ldots, 2^n - 1$  pour les lignes et  $\varepsilon, 0, 00, \ldots, 0^n$  pour les colonnes est nul pour n assez grand. Ceci s'écrit

$$\det \left( a^i \rho^{i(i-1)/2+ij} \right)_{0 \le i, j \le n} = a^{\binom{n}{2}} \rho^{\binom{n+1}{3}} \prod_{0 \le k < l \le n} \left( \rho^l - \rho^k \right) = 0$$

et montre que  $\rho$  est nécessairement une racine de l'unité ou 0, dans l'hypothèse où l'anneau de référence est un corps. Cette condition est d'ailleurs suffisante d'après l'exemple précédent. D'autre part nous verrons que la série

$$f(z) = \prod_{k \ge 0} \left( 1 + (k+1)z^{2^k} \right)$$

n'est pas régulière, alors que

$$F(t) = \sum_{k>0} (k+1)t^k$$

est rationnelle. Il semble donc que F(t) ne peut avoir que des pôles simples racines de l'unité, ce qui signifie que la suite  $(a_k)$  est périodique à partir d'un certain rang.

Pour prouver ceci nous remarquons que la rationalité de F(t) fournit pour  $a_k$  une expression de la forme

$$a_k = \sum_{\rho} P_{\rho}(k) \rho^k$$

en notant  $P_{\rho}$  un polynôme de degré  $n_{\rho} - 1$ , si  $n_{\rho}$  est l'ordre de multiplicité de la racine  $\rho$ . D'autre part nous avons obtenu la rationalité de F(t) en considérant la sous-suite dont les indices sont des  $2^{i}$ , puisque nous avons utilisé la sous-matrice dont les indices de ligne et de colonnes sont respectivement de la forme  $2^{i}$  et  $0^{j}$ . Utilisons maintenant la sous-matrice dont les indices de ligne et de colonnes sont respectivement de la forme  $2^{i+1} + 2^{i}$  et  $0^{j}$ , autrement dit la sous-suite dont les indices sont des nombres à deux bits. Ici encore apparaît une série rationnelle dont la matrice de Hankel est cette fois-ci

$$\begin{pmatrix} a_0a_1 & a_1a_2 & a_2a_3 & a_3a_4 & \cdots \\ a_1a_2 & a_2a_3 & a_3a_4 & a_4a_5 \\ a_2a_3 & a_3a_4 & a_4a_5 & a_5a_6 \\ a_3a_4 & a_4a_5 & a_5a_6 & a_6a_7 \\ \vdots & & & & \end{pmatrix}.$$

Puisque celle-ci utilise les mêmes colonnes d'indice  $0^j$  que la matrice de F(t), la série rationnelle

$$F_1(t) = \sum_{k>0} a_k a_{k+1} t^k$$

est définie par la même relation de récurrence que F(t). L'égalité

$$a_k a_{k+1} = \sum_{\rho_1, \rho_2} P_{\rho_1}(k) P_{\rho_2}(k) (\rho_1 \rho_2)^k$$

doit donner une expression des coefficients de  $F_1(t)$  de la même forme que l'expression de  $a_k$ , ce qui fait que l'ensemble des racines  $\rho$  est stable par multiplication. C'est donc un groupe de racines de l'unité, disons le groupe des racines T-ièmes de l'unité  $\mathbb{U}_T$ . La limitation aux  $a_k$  d'indice k multiple de T permet d'éliminer les racines de l'unité et  $a_{\ell T}$  s'écrit

$$a_{\ell T} = \sum_{\rho} P_{\rho}(\ell T) = Q(\ell),$$

où  $Q(\ell)$  est un polynôme dont le degré est  $\nu-1$  si  $\nu$  est le maximum des multiplicités des  $\rho$ . Il se peut que  $Q(\ell)$  admette quelques racines entières mais  $Q(\ell)$  n'est pas nul pour les  $\ell$  plus grands qu'un certain L. Le remplacement de f(z) par

$$S_0^{LT} f(z) = \prod_{k>0} \left( 1 + a_{k+LT} z^{2^k} \right),$$

qui est aussi régulière, permet de supposer que le polynôme  $Q(\ell)$  associé ne s'annule pas sur les entiers naturels. Cela revient aussi à utiliser une certaine sous-matrice de la matrice de Hankel de f(z) et correspond à un simple décalage sur F(t). La sous-matrice de la matrice de Hankel de f(z) obtenue en ne conservant que les lignes et les colonnes dont les indices sont respectivement de la forme  $1+2^T+\cdots+2^{\ell T}$  et  $1(0^T1)^j$ , liées aux entiers dont l'écriture binaire est dans le langage  $1(0^T1)^*$ , vaut

$$\begin{pmatrix} a_0 & a_0a_T & a_0a_Ta_{2T} & a_0a_Ta_{2T}a_{3T} & \cdots \\ a_0a_T & a_0a_Ta_{2T} & a_0a_Ta_{2T}a_{3T} & a_0a_Ta_{2T}a_{3T}a_{4T} \\ a_0a_Ta_{2T} & a_0a_Ta_{2T}a_{3T} & a_0a_Ta_{2T}a_{3T}a_{4T} & a_0a_Ta_{2T}a_{3T}a_{4T}a_{5T} \\ a_0a_Ta_{2T}a_{3T} & a_0a_Ta_{2T}a_{3T}a_{4T} & a_0a_Ta_{2T}a_{3T}a_{4T}a_{5T} & a_0a_Ta_{2T}a_{3T}a_{4T}a_{5T}a_{6T} \\ \vdots & & & & & & & & \\ \vdots & & & & & & \end{pmatrix}.$$

Comme cette matrice est de rang fini, la série

$$G(t) = \sum_{j \ge \ell_0} \left( \prod_{\ell=\ell_0}^j Q(\ell) \right) t^j$$

est rationnelle ce qui est impossible si  $\nu$ , qui est le degré de  $Q(\ell)$ , est supérieur ou égal à 1. Ainsi la fraction rationnelle n'a que des pôles simples et qui sont tous des racines de l'unité.

L'exemple précédent se généralise aisément à un entier B > 2 et fournit l'énoncé suivant.

#### <span id="page-86-1"></span>Proposition 26. La série

$$\prod_{k>0} \left(1 + a_k z^{B^k}\right),\,$$

à coefficients dans un corps, est B-régulière si et seulement si la suite  $(a_k)$  est périodique à partir d'un certain rang.

#### <span id="page-86-0"></span>4.4 Récurrences

Les suites B-régulières vérifient divers types de récurrence et nous voulons montrer ici celles qui traduisent précisément le fait que les séries B-régulières sont étroitement associées aux séries rationnelles. Nous commençons par un exemple.

EXEMPLE 42 : La complexité du tri fusion dans le cas le pire vérifie la récurrence, du type diviser pour régner,

$$T_n = T_{\lfloor n/2 \rfloor} + T_{\lceil n/2 \rceil} + n - 1.$$

En utilisant cette relation, il n'est pas difficile de vérifier que  $T(z) = \sum_{n \geq 0} T_n z^n$  est  $(\mathbb{Z}, 2)$ -régulière. Un module de type fini adéquat est celui engendré par T(z), T(z)/z,  $2z/(1-z)^2$ ,  $z(1+z)/(1-z)^2$  et  $(1+z)/(1-z)^2$ .

Avec cette base les opérateurs de section  $S_0$  et  $S_1$  ont respectivement pour matrice

$$A_0 = \begin{pmatrix} 2 & 1 & 0 & 0 & 0 \\ 0 & 1 & 0 & 0 & 0 \\ 0 & 1 & 2 & 1 & 1 \\ 1 & 0 & 0 & 1 & 0 \\ 0 & 0 & 0 & 0 & 1 \end{pmatrix}, \quad A_1 = \begin{pmatrix} 1 & 0 & 0 & 0 & 0 \\ 1 & 2 & 0 & 0 & 0 \\ 1 & 0 & 0 & 1 & -1 \\ 0 & 0 & 0 & 0 & 0 \\ 0 & 1 & 2 & 1 & 3 \end{pmatrix}$$

#### CHAPITRE 4. SERIES ´ B-REGULI ´ ERES `

et la repr´esentation lin´eaire est compl´et´ee par

$$\lambda = \begin{pmatrix} 0 & 0 & 0 & 0 & 1 \end{pmatrix}, \quad \gamma = \begin{pmatrix} 1 \\ 0 \\ 0 \\ 0 \\ 0 \end{pmatrix}.$$

La sous-matrice de sa matrice de Hankel obtenue en ne conservant que les lignes d'indice entre 0 et 14 et les colonnes d'indice entre ε et 111 est

$$\begin{pmatrix} 0 & 0 & 0 & 0 & 0 & 1 & 3 & 0 & 0 & 1 & 3 & 5 & 8 & 11 & 14 \\ 0 & 1 & 3 & 5 & 8 & 11 & 14 & 17 & 21 & 25 & 29 & 33 & 37 & 41 & 45 \\ 1 & 5 & 8 & 17 & 21 & 25 & 29 & 49 & 54 & 59 & 64 & 69 & 74 & 79 & 84 \\ 3 & 11 & 14 & 33 & 37 & 41 & 45 & 89 & 94 & 99 & 104 & 109 & 114 & 119 & 124 \\ 5 & 17 & 21 & 49 & 54 & 59 & 64 & 129 & 135 & 141 & 147 & 153 & 159 & 165 & 171 \\ 8 & 25 & 29 & 69 & 74 & 79 & 84 & 177 & 183 & 189 & 195 & 201 & 207 & 213 & 219 \\ 11 & 33 & 37 & 89 & 94 & 99 & 104 & 225 & 231 & 237 & 243 & 249 & 255 & 261 & 267 \\ 14 & 41 & 45 & 109 & 114 & 119 & 124 & 273 & 279 & 285 & 291 & 297 & 303 & 309 & 315 \\ 17 & 49 & 54 & 129 & 135 & 141 & 147 & 321 & 328 & 335 & 342 & 349 & 356 & 363 & 370 \\ 21 & 59 & 64 & 153 & 159 & 165 & 171 & 377 & 384 & 391 & 398 & 405 & 412 & 419 & 426 \\ 25 & 69 & 74 & 177 & 183 & 189 & 195 & 433 & 440 & 447 & 454 & 461 & 468 & 475 & 482 \\ 29 & 79 & 84 & 201 & 207 & 213 & 219 & 489 & 496 & 503 & 510 & 517 & 524 & 531 & 538 \\ 33 & 89 & 94 & 225 & 231 & 237 & 243 & 545 & 552 & 559 & 566 & 573 & 580 & 587 & 594 \\ 37 & 99 & 104 & 249 & 255 & 261 & 267 & 601 & 608 & 615 & 622 & 629 & 636 & 643 & 650 \\ 41 & 109 & 114 & 273 & 279 & 285 & 291 & 657 & 664 & 671 & 678 & 685 & 692 & 699 & 706 \\ \end{pmatrix}$$

Elle est de rang 5 et les colonnes num´eros 1, 2, 3, 4 et 6 d'indices ε, 0, 1, 00 et 10 sont ind´ependantes, ce qui implique que les suites (Tn), (T2n), (T2n+1), (T4n) et (T4n+2) sont ind´ependantes. Comme nous connaissons une repr´esentation de dimension 5, nous pouvons affirmer que T(z) est de rang 5.

En exprimant les colonnes de la sous-matrice en fonction des colonnes d'indice ε, 0, 1, 00 et 10, nous soup¸connons que la suite v´erifie les relations de r´ecurrence suivantes :

```
T4n+1 = 4Tn − 5T2n + T2n+1 + 2T4n,
T4n+3 = −12Tn + 15T2n − 3T2n+1 − 5T4n + 3T4n+2,
T8n = 4Tn − 8T2n + 5T4n,
T8n+1 = 12Tn − 17T2n + T2n+1 + 7T4n,
T8n+2 = 12Tn − 16T2n + 6T4n + T4n+2,
T8n+3 = 4Tn − 5T2n − 3T2n+1 + 2T4n + 3T4n+2,
T8n+4 = −4Tn + 6T2n − 6T2n+1 − 2T4n + 5T4n+2,
T8n+5 = −20Tn + 27T2n − 11T2n+1 − 9T4n + 8T4n+2,
T8n+6 = −36Tn + 48T2n − 16T2n+1 − 16T4n + 11T4n+2,
T8n+7 = −52Tn + 69T2n − 21T2n+1 − 23T4n + 14T4n+2.
```

Il est possible de v´erifier ces relations en utilisant la r´ecurrence initiale, mais nous verrons plus loin une m´ethode plus efficace.

Toutes ces relations n'ont pas le mˆeme int´erˆet. En effet pour construire une repr´esentation lin´eaire qui utilise la base (Tn), (T2n), (T2n+1), (T4n) et (T4n+2), seules les relations

$$\begin{array}{rcl} T_{4n+1} & = & 4T_n - 5T_{2n} + T_{2n+1} + 2T_{4n}, \\ T_{4n+3} & = & -12T_n + 15T_{2n} - 3T_{2n+1} - 5T_{4n} + 3T_{4n+2}, \\ T_{8n} & = & 4T_n - 8T_{2n} + 5T_{4n}, \\ T_{8n+2} & = & 12T_n - 16T_{2n} + 6T_{4n} + T_{4n+2}, \\ T_{8n+4} & = & -4T_n + 6T_{2n} - 6T_{2n+1} - 2T_{4n} + 5T_{4n+2}, \\ T_{8n+6} & = & -36T_n + 48T_{2n} - 16T_{2n+1} - 16T_{4n} + 11T_{4n+2} \end{array}$$

<span id="page-88-0"></span>FIGURE 4.2

Les feuilles de l'arbre donnent la forme des relations de récurrence.

sont utiles, comme on s'en convainc facilement en considérant l'arbre binaire de la figure 4.2. D'ailleurs ces relations définissent complètement la suite quand on connaît les valeurs de  $T_0$ ,  $T_1$ ,  $T_2$ . Elles se traduisent par une nouvelle représentation linéaire de dimension 5 avec les matrices

$$A_0 = \begin{pmatrix} 0 & 0 & 4 & 4 & 12 \\ 1 & 0 & -5 & -8 & -16 \\ 0 & 0 & 1 & 0 & 0 \\ 0 & 1 & 2 & 5 & 6 \\ 0 & 0 & 0 & 0 & 1 \end{pmatrix}, \quad A_1 = \begin{pmatrix} 0 & 0 & -12 & -4 & -36 \\ 0 & 0 & 15 & 6 & 48 \\ 1 & 0 & -3 & -6 & -16 \\ 0 & 0 & -5 & -2 & -16 \\ 0 & 1 & 3 & 5 & 11 \end{pmatrix}$$

$$\lambda = \begin{pmatrix} 0 & 0 & 0 & 0 & 1 \end{pmatrix}, \quad \gamma = \begin{pmatrix} 1 \\ 0 \\ 0 \\ 0 \\ 0 \end{pmatrix}.$$

Toutes les séries régulières vérifient des récurrences du même type que celle que nous venons de rencontrer. Pour exposer ceci nous avons besoin de quelques notions supplémentaires.

**Définition 31.** L'algèbre engendrée par les opérateurs de B-section  $S_{B,r}$  est notée  $\mathbb{A}\langle S_* \rangle$ .

**Proposition 27.** L'algèbre  $\mathbb{A}\langle S_* \rangle$  est isomorphe à l'algèbre des polynômes  $A\langle \mathcal{X} \rangle$ .

DÉMONSTRATION. Il suffit de vérifier que la famille  $(S_w)_{w \in \mathcal{X}^*}$  est libre. Si  $\sum_w \lambda_w S_w = 0$ , l'application de cet opérateur à  $z^n$ , où  $n = \overline{1u}$  et u est le mot le plus long qui donne un coefficient  $\lambda$  non nul, donne le polynôme nul et le coefficient de z est  $\lambda_u$ , qui est donc nul.

**Définition 32.** Le B-annulateur  $\mathcal{I}_f$  d'une série f(z) est l'idéal à gauche des  $\sum_w \lambda_w S_w \in \mathbb{A}\langle S_* \rangle$  qui s'annulent sur f(z).

#### CHAPITRE 4. SERIES ´ B-REGULI ´ ERES `

L'alg`ebre AhS∗i et l'id´eal I<sup>f</sup> ne sont que des versions ´edulcor´ees des notions d'alg`ebre et d'id´eal syntactiques dues `a Ch. Reutenauer [\[62,](#page-230-14) p. 45].

Exemple 43 : Reprenons la s´erie T(z) associ´e au tri-fusion dans le cas le pire. Les relations de r´ecurrence ci-dessus expriment des relations de d´ependance lin´eaires entre les sections de la s´erie et nous pourrions tout aussi bien les ´ecrire de la fa¸con suivante (rappelons que S<sup>w</sup> est le compos´e Sr<sup>N</sup> · · · Sr<sup>0</sup> si w = r<sup>N</sup> · · · r<sup>0</sup> ∈ X <sup>∗</sup> , en particulier S<sup>ε</sup> est l'identit´e) :

```
S01T(z) = 4SεT(z) − 5S0T(z) + S1T(z) + 2S00T(z),
S11T(z) = −12SεT(z) + 15S0T(z) − 3S1T(z) − 5S00T(z) + 3S10T(z),
S000T(z) = 4SεT(z) − 8S0T(z) + 5S00T(z),
S010T(z) = 12SεT(z) − 16S0T(z) + 6S00T(z) + S10T(z),
S100T(z) = −4SεT(z) + 6S0T(z) − 6S1T(z) − 2S00T(z) + 5S10T(z),
S110T(z) = −36SεT(z) + 48S0T(z) − 16S1T(z) − 16S00T(z) + 11S10T(z).
```

Ainsi l'op´erateur S<sup>01</sup> − 4S<sup>ε</sup> + 5S<sup>0</sup> − S<sup>1</sup> − 2S<sup>00</sup> est dans le noyau I<sup>T</sup> . La composition `a gauche par S<sup>0</sup> montre qu'il en est de mˆeme de l'op´erateur S<sup>001</sup> −4S<sup>0</sup> + 5S<sup>00</sup> −S<sup>01</sup> −2S000. Celui-ci fournit la relation de r´ecurrence

$$T_{8n+1} = 4T_{2n} - 5T_{4n} + T_{4n+1} - 2T_{8n}.$$

Pour tout dire, cette multiplication par S<sup>0</sup> ´equivaut `a une substitution de 2n `a n dans les relations de r´ecurrences. A partir de ces relations, on peut retrouver toutes les relations de r´ecurrences de ce type ` v´erifi´ees par la suite. Par exemple le fait que S<sup>000</sup> − 4S<sup>ε</sup> + 8S<sup>0</sup> − 5S<sup>00</sup> et S<sup>01</sup> − 4S<sup>ε</sup> + 5S<sup>0</sup> − S<sup>1</sup> − 2S<sup>00</sup> soient dans I<sup>T</sup> implique que S<sup>001</sup> − 12S<sup>ε</sup> + 17S<sup>0</sup> − S<sup>1</sup> − 7S<sup>00</sup> est dans I<sup>T</sup> , c'est-`a-dire que la suite (Tn) v´erifie la r´ecurrence vue plus haut

$$T_{8n+1} = 12T_n - 17T_{2n} + T_{2n+1} + 7T_{4n}.$$

D´efinition 33. Un code suffixe est une partie C de X ∗ qui v´erifie la propri´et´e suivante : si elle contient un mot, alors elle ne contient pas ses suffixes stricts (ses facteurs droits propres). Un code suffixe est complet si tout mot assez long poss`ede un suffixe dans C.

Une partie suffixielle S est une partie de X ∗ , qui d`es qu'elle contient un mot, contient tous ses suffixes.

Exemple 44 : A l'arbre de la figure [4.2](#page-88-0) est naturellement associ´e celui de la figure [4.3.](#page-90-0) Les feuilles fournissent le code suffixe complet C = {000, 100, 010, 110, 01, 11} et les nœuds internes donnent la partie suffixielle S = {ε, 0, 1, 00, 10}.

On montre [\[13,](#page-228-1) p. 41] qu'il y a bijection entre les codes suffixes complets finis et les parties suffixielles non vides, le passage se faisant par les formules S = X ∗ \ CX <sup>∗</sup> et C = X S \ S.

<span id="page-89-0"></span>Th´eor`eme 12 (Th´eor`eme des r´ecurrences typiques). Si f(z) une s´erie B-r´eguli`ere, il existe une partie suffixielle finie S de X ∗ , de code suffixe associ´e C, telle que la s´erie f(z) v´erifie les relations

$$S_c f(z) = \sum_{s \in \mathcal{S}} \alpha_{c,s} S_s f(z) \quad (c \in \mathcal{C}).$$

Si l'anneau de r´ef´erence est un corps, on peut de plus affirmer que le nombre d'´el´ements de S est le rang de f(z), que les Ssf(z) (s ∈ S) forment une base de l'espace stable par section engendr´e par f(z) et que l'id´eal annulateur I<sup>f</sup> est engendr´e par les S<sup>c</sup> − P <sup>s</sup>∈S αc,sS<sup>s</sup> (c ∈ C).

Demonstration ´ . Commen¸cons par supposer que l'anneau de r´ef´erence est un corps K. Si rg f = 0, il n'y a rien `a faire ; nous prenons pour S la partie vide et C est r´eduit au mot vide. Sinon nous construisons pas `a pas la partie S de fa¸con `a avoir sans cesse une partie suffixielle. Nous posons d'abord S = {ε} et C = ∅ puis nous regardons successivement les sections Srf(z) dans l'ordre r = 0, 1, . . . c'est-`a-dire les colonnes de la

<span id="page-90-0"></span> $FIGURE \ 4.3 \\ Les \ étiquettes \ des \ feuilles forment un code suffixe complet.$ 

matrice de Hankel dans leur ordre naturel. Chaque section  $S_rf(z)$  ou bien est indépendante des précédentes et nous mettons  $x_r$  dans  $\mathcal{S}$ , ou bien est dépendante des précédentes et nous mettons  $x_r$  dans  $\mathcal{C}$ , nous l'exprimons en fonction des  $S_sf(z)$ , où s est déjà dans  $\mathcal{S}$ . Nous considérons ensuite dans l'ordre les mots u qui sont dans  $\mathcal{S}$  et pour chacun nous regardons les  $S_rS_uf(z)$  avec r successivement égal à  $0, 1, \ldots$  Nous appliquons ce procédé autant que faire se peut. Comme l'espace vectoriel engendré par les sections est de dimension  $N = \operatorname{rg} f$ , ce calcul termine en considérant au plus  $1 + B + \cdots + B^{N-1}$  sections et la partie obtenue  $\mathcal{S}$  est suffixielle. La partie  $\mathcal{C}$  obtenue est clairement le code suffixe associé. Les relations obtenues sont de la forme indiquée et vérifient même une contrainte supplémentaire qui s'exprime par  $\alpha_{c,s} = 0$  si  $c \prec s$ .

Pour le cas général, nous reprenons la démonstration de [62, p. 30]. Si  $A_r$  ( $0 \le r < B$ ),  $\lambda$ ,  $\gamma$  est une représentation linéaire de f(z) de dimension N, nous notons  $A_{w_1 \cdots w_l}$  le produit  $A_{w_1} \cdots A_{w_l}$  et nous considérons le sous-anneau  $\mathbb{B}$  de  $\mathbb{A}$  engendré par les coefficients des matrices  $\lambda$ ,  $\gamma$  et  $A_0$ ,  $A_1$ , .... Cet anneau est de type fini et donc nœthérien. Il en résulte que  $\mathbb{B}^N$  est un  $\mathbb{B}$ -module nœthérien. Si  $\mathcal{S}$  est une partie de  $\mathcal{X}^*$ , nous notons  $\mathcal{M}(\mathcal{S})$  le sous-module de  $\mathbb{B}^N$  engendré par les  $\lambda A_w$  pour w dans  $\mathcal{S}$ . La famille des sous-modules  $\mathcal{M}(\mathcal{S})$  obtenue en faisant varier  $\mathcal{S}$  dans l'ensemble des parties suffixielles finies de  $\mathcal{X}^*$  admet un élément maximal. Appelons  $\mathcal{S}$  une partie suffixielle finie qui fournit ce sous-module et  $\mathcal{C}$  le code suffixe complet associé. Pour chaque c pris dans  $\mathcal{C}$ , nous avons  $\mathcal{M}(\mathcal{S}) = \mathcal{M}(\mathcal{S} \cup \{c\})$  d'où une relation

$$\lambda A_c = \sum_{s \in \mathcal{S}} \alpha_{c,s} \lambda A_s.$$

Si l'anneau de référence est un corps, la démonstration précédente fournit un moyen pratique d'obtenir une représentation linéaire et des relations de récurrence pour une série régulière.

**Définition 34.** Une représentation linéaire obtenue par l'algorithme exposé dans la démonstration précédente sera dite typique.

<span id="page-90-1"></span>La majoration du nombre de sections considérées dans la démonstration ou encore la forme des relations de récurrence fournissent tout de suite un théorème d'égalité à la Eilenberg-Schützenberger [31, p. 143].

**Théorème 13** (Théorème d'égalité). Si f(z) est une série régulière à coefficients dans un anneau intègre, de rang inférieur ou égal à N et telle que  $f_n = 0$  pour tous les entiers n strictement inférieurs à  $B^N$  alors f(z) = 0.

En particulier, pour vérifier que deux représentations linéaires de dimension  $N_1$  et  $N_2$  définissent la même série régulière, il suffit de calculer les valeurs pour les entiers de 0 à  $B^{N_1+N_2}-1$ .

EXEMPLE 45 : Les deux représentations linéaires que nous avons rencontrées dans l'étude de la suite  $(T_n)$  liée au tri-fusion sont équivalentes. En effet ces représentations utilisaient respectivement comme base T(z), T(z)/z,  $2z/(1-z)^2$ ,  $z(1+z)/(1-z)^2$  et  $(1+z)/(1-z)^2$  d'une part et T(z),  $S_0T(z)$ ,  $S_1T(z)$ ,  $S_0T(z)$  et  $S_{10}T(z)$  d'autre part. La fusion ces deux bases en une famille à 9 éléments T(z), T(z)/z, ..., T(z)/z, ..., T(z)/z, ..., T(z)/z, ..., T(z)/z, ..., T(z)/z, ..., T(z)/z, ..., T(z)/z, ..., T(z)/z, ..., T(z)/z, ..., T(z)/z, ..., T(z)/z, ..., T(z)/z, ..., T(z)/z, ..., T(z)/z, ..., T(z)/z, ..., T(z)/z, ..., T(z)/z, ..., T(z)/z, ..., T(z)/z, ..., T(z)/z, ..., T(z)/z, ..., T(z)/z, ..., T(z)/z, ..., T(z)/z, ..., T(z)/z, ..., T(z)/z, ..., T(z)/z, ..., T(z)/z, ..., T(z)/z, ..., T(z)/z, ..., T(z)/z, ..., T(z)/z, ..., T(z)/z, ..., T(z)/z, ..., T(z)/z, ..., T(z)/z, ..., T(z)/z, ..., T(z)/z, ..., T(z)/z, ..., T(z)/z, ..., T(z)/z, ..., T(z)/z, ..., T(z)/z, ..., T(z)/z, ..., T(z)/z, ..., T(z)/z, ..., T(z)/z, ..., T(z)/z, ..., T(z)/z, ..., T(z)/z, ..., T(z)/z, ..., T(z)/z, ..., T(z)/z, ..., T(z)/z, ..., T(z)/z, ..., T(z)/z, ..., T(z)/z, ..., T(z)/z, ..., T(z)/z, ..., T(z)/z, ..., T(z)/z, ..., T(z)/z, ..., T(z)/z, ..., T(z)/z, ..., T(z)/z, ..., T(z)/z, ..., T(z)/z, ..., T(z)/z, ..., T(z)/z, ..., T(z)/z, ..., T(z)/z, ..., T(z)/z, ..., T(z)/z, ..., T(z)/z, ..., T(z)/z, ..., T(z)/z, ..., T(z)/z, ..., T(z)/z, ..., T(z)/z, ..., T(z)/z, ..., T(z)/z, ..., T(z)/z, ..., T(z)/z, ..., T(z)/z, ..., T(z)/z, ..., T(z)/z, ..., T(z)/z, ..., T(z)/z, ..., T(z)/z, ..., T(z)/z, ..., T(z)/z, ..., T(z)/z, ..., T(z)/z, ..., T(z)/z, ..., T(z)/z, ..., T(z)/z, ..., T(z)/z, ..., T(z)/z, ..., T(z)/z, ..., T(z)/z, ..., T(z)/z, ..., T(z)/z, ..., T(z)/z, ..., T(z)/z, ..., T(z)/z, ..., T(z)/z, ..., T(z)/z, ...,

Revenons sur le théorème des récurrences typiques par un énoncé qui sera utile au chapitre 7.

<span id="page-91-1"></span>**Proposition 28.** Une représentation linéaire  $A_0, A_1, \ldots, \lambda, \gamma$  de dimension N d'une série B-régulière est réduite si et seulement si les produits  $\lambda A_w$  et  $A_w \gamma$ , avec  $w \in \mathcal{X}^*$ , engendrent respectivement  $\mathbb{K}^{1 \times N}$  et  $\mathbb{K}^{N \times 1}$ .

Si  $A_0, A_1, \ldots, \lambda$ ,  $\gamma$  est une représentation linéaire réduite, standard et typique d'une série B-régulière de rang N, il existe N mots  $u_1, u_2, \ldots, u_N$ , pris dans  $\varepsilon + \mathcal{X}_+\mathcal{X}^*$ , tels que les  $\lambda A_{u_1}, \ldots, \lambda A_{u_N}$  engendrent  $\mathbb{K}^{1\times N}$  et N mots  $v_1, v_2, \ldots, v_N$  tels que les  $A_{v_1}\gamma, \ldots, A_{v_N}\gamma$  constituent la base canonique de  $\mathbb{K}^{N\times 1}$ .

DÉMONSTRATION. Nous ne démontrons que le second point de la proposition, car le premier est issu de [13, p. 37]. Pour ce qui est des  $A_w\gamma$ , il existe, d'après le théorème des récurrences typiques, une partie suffixielle  $\mathcal S$  telle que les sections  $S_sf(z)$  forment une base de l'espace stable par section engendré par la série f(z). Avec une telle base, les  $A_s\gamma$  sont alors les vecteurs de la base canonique de  $\mathbb C^N$ . Nous numérotons les éléments de  $\mathcal S$  de façon que  $A_{v_j}\gamma$  soit le j-ième vecteur de base de  $\mathbb C^N$ . Quant aux  $\lambda A_w$ , l'élimination des 0 à gauche provient du fait que la représentation obtenue est standard.

#### <span id="page-91-0"></span>4.5 Propriétés de clôture

Allouche et Shallit [6, p. 174] ont caractérisé les séries rationnelles qui sont B-régulières quand l'anneau de référence est un corps.

**Proposition 29.** Une fraction rationnelle sur un corps  $\mathbb{K}$  est B-régulière si et seulement si ses pôles sont des racines de l'unité, dans la clôture algébrique de  $\mathbb{K}$ . En particulier une fraction rationnelle sur un corps fini est B-régulière.

DÉMONSTRATION. Les sections d'une série rationnelle ont pour pôles les puissances B-ièmes des pôles de la fraction. Si la série rationnelle est B-régulière les pôles des séries, qui sont dans l'espace de dimension finie stable par section, forment un ensemble fini stable par l'élévation à la puissance B, donc sont des racines de l'unité. La réciproque est évidente car il suffit, par décomposition en éléments simples dans une extension convenable, de considérer les fractions de la forme  $1/(1-\omega z)^N$ , où  $\omega$  est une racine de l'unité.

EXEMPLE 46 : En particulier, si l'anneau de référence est un corps, la série génératrice d'une suite géométrique  $\sum_{n} \rho^{n} z^{n} = 1/(1-\rho z)$  est régulière si et seulement  $\rho$  est 0 ou une racine de l'unité [6, p. 173].

Si les pˆoles de la fraction rationnelle sont des racines N-i`emes de l'unit´e et si l'ordre maximum de ces pˆoles est k, toutes les sections v´erifient cette mˆeme propri´et´e, ce qui fait que le rang de la fraction comme s´erie B-r´eguli`ere est au plus N (k + 1).

Exemple 47 : La s´erie g´en´eratrice du chiffre d'indice k de l'´ecriture en base B est la s´erie rationnelle (cf. page )

$$\epsilon_k(z) = \frac{1 - z^{B^k}}{1 - z} \left( \sum_{1 \le r < B} r z^{rB^k} \right) \frac{1}{1 - z^{B^{k+1}}}$$

et son rang est k + 2. Ceci est conforme `a la majoration que nous venons de donner. En pratique cette majoration est trop large parce que la fraction rationnelle poss`ede une sym´etrie par rapport `a ses pˆoles. Ici tous les pˆoles sont simples et n'interviennent que par la fraction 1/(1 − z <sup>B</sup>k+1 ), ce qui fait que les r´esidus ne sont pas ind´ependants les uns des autres.

Les s´eries (A,B)-r´eguli`eres forment ´evidemment un module sur A.

Proposition 30. Si f(z) et g(z) sont r´eguli`eres il en est de mˆeme de f(z)+g(z) et on a l'in´egalit´e rg (f + g) ≤ rg f + rg g.

Examinons les diff´erents produits que l'on peut appliquer aux s´eries r´eguli`eres. La concat´enation dans X ∗ se traduit par une op´eration non commutative dans les s´eries formelles, que nous notons ici , et qui est d´efinie par

$$z^n \diamond z^m = z^{B^{\lambda_B(m)}n + m}.$$

Evidemment elle est associative et admet 1 comme neutre. Plus lourdement, si

$$f = \sum_{n \ge 0} f_n z^n \text{ et } g = \sum_{n \ge 0} g_n z^n$$

alors la s´erie h = f g a pour coefficients les

$$h_n = \sum_{B^{\lambda(l)}k+l=n} f_k g_l$$

et le nombre de termes de cette somme est le nombre de chiffres non nuls dans l'´ecriture en base B de n augment´e de 1.

Exemple 48 : Clairement la relation dans N : n m si et seulement si n˜ est un suffixe de ˜m est une relation d'ordre. Dans l'esprit de Rota [\[29\]](#page-229-10), la fonction ζ est

$$\zeta(z) = \frac{1}{1-z}$$

et son carr´e

$$\zeta^{\diamond 2}(z) = \frac{1}{1-z} \left( 1 + \sum_{k \ge 0} z^{B^k} \frac{1 - z^{B^k(B-1)}}{1 - z^{B^{k+1}}} \right)$$

donne le nombre de diviseurs de chaque entier, c'est-`a-dire le nombre de chiffres non nuls augment´e de 1.

La notion de clˆoture rationnelle se traduit par le r´esultat suivant.

Proposition 31. L'ensemble des s´eries B-r´eguli`eres `a coefficients dans A est la plus petite partie R de A[[z]] v´erifiant

Figure 4.4 Le graphe de la relation l'´ecriture binaire de n est un suffixe de celle de m .

— A[z] ⊂ R, — R + R ⊂ R, — AR ⊂ R, — R R ⊂ R, — f ∈ R, f(0) = 0 ⇒ P k≥0 f <sup>k</sup> ∈ R.

Le produit , s'il est naturel ici, ne paraˆıt pas avoir beaucoup d'utilisations. Le produit usuel et le produit de Hadamard sont plus dignes d'attention.

Th´eor`eme 14. L'ensemble des s´eries B-r´eguli`eres est stable par produit usuel et produit de Hadamard. Si f et g sont B-r´eguli`eres, le rang de fg est au plus 2 rg f rg g et celui de f  g est au plus rg f rg g.

Pour le produit de Hadamard, ceci provient directement du r´esultat similaire pour les s´eries rationnelles. Pour le produit usuel il est dˆu `a Allouche et Shallit [\[6,](#page-228-9) p. 173] et nous allons en redonner une d´emonstration.

Demonstration ´ . Soient f et g deux s´eries B-r´eguli`eres. Quitte `a utiliser le sous-anneau engendr´e par les coefficients des matrices de repr´esentations lin´eaires de f et g, on peut supposer que l'anneau est nœth´erien. Soient F et G deux sous-modules de type fini de A[[z]] contenant respectivement f et g et stable par les op´erateurs de B-section. Pour conclure il suffit de montrer que le sous-module M = FG + zFG, qui contient le produit fg, est stable lui aussi. D'apr`es la formule (cf. page )

$$S_r(uv) = \sum_{s+t \equiv r \bmod B} z^{(s+t) \div B} S_s(u) S_t(v),$$

o`u, rappelons le, a ÷ b d´esigne le quotient dans la division euclidienne de a par b, il est clair que

$$S_r(\mathcal{FG}) \subset \mathcal{M}$$
.

En outre, si φ ∈ F et ψ ∈ G,

$$S_r(z\phi\psi) = z^{(1+t) \div B} S_t(\phi\psi),$$

o`u le t est d´etermin´e par

$$t \equiv r - 1 \bmod B.$$

En particulier l'exposant de z ne peut valoir 1 (c'est-`a-dire ˆetre non nul) que si t = B − 1. Le calcul de St(φψ) ram`ene au cas pr´ec´edent, ce qui permet de conclure, en remarquant que dans le mauvais cas o`u t = B − 1, il n'y a justement pas de z en facteur dans les termes de St(φψ).

La majoration du rang d´ecoule directement de la d´emonstration. Il en est de mˆeme pour le produit de Hadamard en utilisant la d´emonstration classique pour les s´eries rationnelles [\[13,](#page-228-1) p. 21].

Exemple 49 : Greene et Knuth [\[40,](#page-229-11) p. 25 `a 28] consid`erent la suite f(n) d´efinie par

$$f(n) = 1 + \min_{i} \left\{ \frac{i-1}{n} f(i-1) + \frac{n-i}{n} f(n-i) \right\},$$

en liaison avec le coˆut minimal de la recherche d'un entier fix´e entre 1 et n. Les diff´erences secondes de la suite d´efinie par g(n) = nf(n), g(0) = 0 et g(1) = 0, sont donn´ees par

$$\Delta^2 g(n) = \begin{cases} 2 & \text{si } n \text{ est une puissance de 2} \\ 1 & \text{si } n \text{ est pair sans être une puissance de 2} \\ -1 & \text{si } n \text{ est impair,} \end{cases}$$

ce qui fait que la s´erie g´en´eratrice g(z) vaut

$$g(z) = \frac{1}{(1-z)^2} \left( \frac{1}{1+z} + \sum_{k \ge 0} z^{2^k} \right).$$

Il en r´esulte que g(z) est (Z,2)-r´eguli`ere comme produit de s´eries (Z,2)-r´eguli`eres.

Proposition 32. La d´eriv´ee d'une s´erie formelle B-r´eguli`ere est B-r´eguli`ere et son rang est moindre que 4 rg f.

Demonstration ´ . La d´eriv´ee de la s´erie formelle f(z) n'est rien d'autre que le produit de Hadamard de la s´erie d´ecal´ee (f(z) − f(0))/z et de 1/(1 − z) 2 . La premi`ere est B-r´eguli`ere et de rang inf´erieur `a 2 rg f. La majoration du rang de f 0 (z) d´ecoule du r´esultat sur le produit de Hadamard et du fait que 1/(1 − z) 2 est de rang 2.

Exemple 50 : La d´eriv´ee de la s´erie de Thue-Morse est 2-r´eguli`ere de rang 3 et admet la repr´esentation lin´eaire d´efinie par

$$A_0 = \begin{pmatrix} 0 & 0 & 0 \\ 1 & 0 & -2 \\ 0 & 1 & 3 \end{pmatrix}, \quad A_1 = \begin{pmatrix} 2 & 0 & 0 \\ 0 & -4 & -6 \\ 0 & 1 & 1 \end{pmatrix}$$

et

$$\lambda = \begin{pmatrix} -1 & -1 & -1 \end{pmatrix}, \quad \gamma = \begin{pmatrix} 1 \\ 0 \\ 0 \end{pmatrix},$$

en prenant comme base µ 0 (z), S0µ 0 (z) et S00µ 0 (z). Puisque la s´erie de Thue-Morse est de rang 1, la majoration du rang est coh´erente.

#### <span id="page-95-0"></span>4.6 Coefficients des s´eries B-r´eguli`eres

Les coefficients des s´eries rationnelles v´erifient des propri´et´es arithm´etiques qui admettent une traduction imm´ediate pour les s´eries r´eguli`eres. Par exemple les s´eries B-r´eguli`eres v´erifient un crit`ere d'Eisenstein [\[13,](#page-228-1) p. 30], qui est `a comparer avec celui de la page .

Proposition 33. Soient A un anneau int`egre, K son corps des fractions et f ∈ K[[z]] une s´erie (K, B)-r´eguli`ere. Il existe un ´el´ement non nul a ∈ A tel que la s´erie

$$\sum_{n\geq 0} f_n a^{1+\lambda_B(n)} z^n$$

soit (A, B)-r´eguli`ere.

Demonstration ´ . Il suffit d'utiliser une repr´esentation lin´eaire de f(z) et de prendre pour a un multiple commun des d´enominateurs des matrices utilis´ees.

Le cas le plus utile est celui des s´eries `a coefficients rationnels.

Proposition 34. Soit f ∈ Q[[z]] un s´erie B-r´eguli`ere. Il existe un entier a ≥ 1 tel que

$$a^{1+\lambda_B(n)}f_n \in \mathbb{Z}$$

pour tout entier n. En particulier

$$f_n = 0 \text{ ou } |f_n| > \frac{1}{2a^2 n^{\log_B a}}.$$

Exemple 51 : La s´erie du logarithme

$$\log(1+z) = \sum_{n\geq 1} (-1)^{n+1} \frac{z^n}{n} \in \mathbb{Q}[[z]]$$

n'est pas B-r´eguli`ere (pour tout B), car il n'y a pas d'entier a > 0 tel que

$$n \mid a^{1+\lambda_B(n)}$$

pour tout n.

Cet exemple montre qu'une primitive de s´erie B-r´eguli`ere n'est g´en´eralement pas B-r´eguli`ere. Les coefficients d'une s´erie B-r´eguli`ere ont une croissance polynomiale [\[6\]](#page-228-9), ce qui correspond `a la croissance exponentielle des coefficients d'une s´erie rationnelle [\[13,](#page-228-1) p. 30].

Th´eor`eme 15. Soit f ∈ C[[z]] une s´erie B-r´eguli`ere. Il existe un r´eel α tel que

$$|f_n| = O(n^{\alpha}).$$

Demonstration ´ . Il suffit d'utiliser une borne sur les coefficients des matrices d'une repr´esentation lin´eaire de f(z) pour obtenir une majoration de ce type.

Exemple 52 : La s´erie r´eguli`ere

$$f(z) = \prod_{k \ge 0} (1 + a z^{B^k})$$

a pour ordre de croissance α = ln |a|/ ln B, ce qui signifie que son coefficient d'indice n est un O(n α+ ) pour tout > 0. Ceci montre que tout r´eel est l'ordre de croissance d'une s´erie r´eguli`ere.

Figure 4.5

A chaque preuve par neuf est associ´ee une suite qui s'exprime par une combinaison Pc<sup>k</sup> <sup>k</sup> des chiffres <sup>k</sup> de l'´ecriture en base B et toutes ces suites ont un comportement en ln n. Ici est illustr´ee la preuve par 7 en base 10 exprim´ee par s7(n) = P(−1)<sup>i</sup> (3<sup>i</sup> + 3 3i+1 + 2 3i+2). Le caract`ere 1000 r´egulier de cette suite saute aux yeux.

En ce qui concerne la croissance des coefficients, qui sera reprise au chapitre 7, nous citons pour m´emoire le r´esultat suivant [\[13,](#page-228-1) p. 120], qui n'est cependant gu`ere utile en pratique car la majoration est ´evidente dans les exemples.

Proposition 35. Si f(z) est une s´erie (Z, B)-r´eguli`ere admettant une repr´esentation lin´eaire r´eduite A0, . . . , AB−1, λ, γ, alors

$$f_n \underset{n \to +\infty}{=} O(\ln^\beta n)$$

pour un certain r´eel β ≥ 0 si et seulement si l'ensemble des traces de tous les produits de matrices Ar, 0 ≤ r < B, est fini.

Exemple 53 : Il n'est pas difficile de v´erifier qu'un entier n est divisible par 7 si et seulement la somme

$$s_7(n) = \sum_{i \ge 0} (-1)^i \epsilon_{3i} + 3 \sum_{i \ge 0} (-1)^i \epsilon_{3i+1} + 2 \sum_{i \ge 0} (-1)^i \epsilon_{3i+2}$$

est divisible par 7, en notant ` · · · <sup>0</sup> son ´ecriture en base 10.

Evidemment s7(1000n + r) = −s7(n) + s7(r) et (s7(n)) est donc une suite 1000-r´eguli`ere de rang 2. Une repr´esentation lin´eaire r´eduite est donn´ee par les matrices

$$A_r = \begin{pmatrix} -1 & 0 \\ s_7(r) & 1 \end{pmatrix}, \quad r = 0, \dots, 999,$$

en prenant comme base (s7(n)) et la suite constante de valeur 1. Il est clair que les traces de tous les produits de A<sup>r</sup> ne peuvent prendre comme valeurs que 0 et 2, car ces produits ont pour valeurs propres 1 et ±1. D'autre part une grossi`ere majoration montre que s7(n) est plus petit que trois fois la somme des chiffres de n et donc que 3 log<sup>10</sup> n. D'ailleurs s7(n) est semblable `a log n comme on le voit en consid´erant

#### CHAPITRE 4. SÉRIES B-RÉGULIÈRES

les entiers dont l'écriture verifie  $\epsilon_k = 1$  si k est congru à 1, 2 ou 3 modulo 6 et vaut 0 sinon. Il est clair que cette argumentation s'applique à toutes les *preuves par neuf* que l'on peut inventer.

Une série régulière f(z) est directement liée à une série rationnelle S et il est naturel de s'intéresser à l'image commutative F(t) de S. Comme tous les mots de longueur  $\ell$  donnent le même monôme, on l'obtient en sommant la série suivant les intervalles  $[B^{\ell-1}, B^{\ell}]$ .

<span id="page-97-0"></span>**Définition 35.** La série condensée d'une série formelle  $f(z) \in \mathbb{A}[[z]]$  est

$$Kf(t) = f_0 + \sum_{\ell \ge 1} \left( \sum_{B^{\ell-1} \le n < B^{\ell}} f_n \right) t^{\ell}.$$

L'application K est l'opérateur de condensation.

L'image commutative d'une série rationnelle est rationnelle et cette définition admet un corollaire immédiat.

Proposition 36. La série condensée d'une série régulière est rationnelle.

Les propriétés de clôture des séries B-régulières montrent que non seulement Kf(t) est rationnelle si f(z) est régulière, mais aussi

$$\sum_{\ell \ge 1} \left( \sum_{B^{\ell-1} - r \le n < B^{\ell} - r} f_n \right) t^{\ell}, \quad \sum_{\ell \ge 0} f_{B^{\ell} + r} t^{\ell}, \quad \sum_{\ell \ge 0} \left( \sum_{B^{\ell} \le n < B^{\ell+1}} \binom{n+m}{m} f_n \right) t^{\ell},$$

par exemple, en utilisant respectivement le produit de Cauchy avec  $z^r$  et le produit de Hadamard avec  $\sum_{\ell>0} z^{B^\ell+r}$  et  $\frac{1}{(1-z)^{m+1}}$ , qui sont des séries régulières.

EXEMPLE 54 : Nous avons déjà vu que la série, dont le coefficient d'indice n est  $r_2(n)$ , la valeur du miroir de l'écriture binaire de l'entier n,

$$r(z) = \sum_{n \ge 0} r_2(n) z^n$$

est  $(\mathbb{Z},2)$ -régulière et qu'une expression rationnelle de la série associée est

$$R = x_1(x_0 + x_1)^* + 2x_1(2(x_0 + x_1))^*x_1(x_0 + x_1)^*.$$

La condensée vaut

$$Kr(t) = t\frac{1}{1-2t} + \frac{2t}{1-4t}t\frac{1}{1-2t} = \frac{t}{1-4t}$$

ce que l'on peut vérifier facilement en raisonnant directement sur les écritures binaires. D'ailleurs ceci saute aux yeux sur la figure 4.6.

Exemple 55 : La série

$$f(z) = \prod_{k>0} \left( 1 + z^{2^k} + z^{2 \cdot 2^k} \right)$$

 $=1+z+2z^2+z^3+3z^4+2z^5+3z^6+z^7+4z^8+3z^9+5z^{10}+2z^{11}+5z^{12}+3z^{13}+4z^{14}+z^{15}+5z^{16}+4z^{17}+\cdots$ 

est 2-régulière et une représentation linéaire est donnée par

$$A_0 = \begin{pmatrix} 1 & 0 \\ 1 & 1 \end{pmatrix}, \quad A_1 = \begin{pmatrix} 1 & 1 \\ 0 & 1 \end{pmatrix},$$

<span id="page-98-0"></span>Figure 4.6

La suite miroir pr´esente un d´ecoupage naturel par les puissances de 2. D'une tranche `a la suivante l'´echelle est multipli´ee par 2 et la somme des valeurs est multipli´ee par 4.

$$\gamma = \begin{pmatrix} 1 \\ 0 \end{pmatrix}, \quad \lambda = \begin{pmatrix} 1 & 0 \end{pmatrix}.$$

Nous en tirons la s´erie rationnelle associ´ee

$$S = \varepsilon + x_1 \left[ \varepsilon + (x_0 + x_1)^* x_0 \right] \left[ x_0 + x_1 + x_1 (x_0 + x_1)^* x_0 \right]^*$$

et la s´erie condens´ee

$$Kf(t) = 1 + t\left(1 + \frac{t}{1 - 2t}\right)\frac{1}{1 - (2t + t^2/(1 - 2t))} = \frac{1 - 2t}{1 - 3t} = 1 + \sum_{\ell \ge 1} 3^{\ell - 1} t^{\ell}.$$

Le fait que Kf(t) soit rationnelle quand f(z) est r´eguli`ere impose une forte contrainte sur le comportement asymptotique des coefficients de la s´erie et on peut utiliser ceci comme on emploie la notion de densit´e pour les langages ou les s´eries rationnelles [\[63,](#page-230-12) p. 92].

Exemple 56 : Prouvons une fois de plus que la s´erie du logarithme n'est pas B-r´eguli`ere. La s´erie condens´ee de

$$\frac{1}{z}\ln\frac{1}{1-z} = \sum_{n\geq 0} \frac{z^n}{n+1}$$

est

$$F(t) = 1 + \sum_{\ell \ge 1} (H_{B^{\ell}} - H_{B^{\ell-1}}) t^{\ell},$$

en notant H<sup>n</sup> le n-i`eme nombre harmonique. L'´egalit´e

$$H_{B^{\ell}} - H_{B^{\ell-1}} = \lim_{\ell \to +\infty} \ln B + o(1)$$

et le fait que ln B est transcendant montre que F(t) n'est pas rationnelle, car l'´eventuelle limite de la suite des coefficients d'une fraction rationnelle est alg´ebrique sur le corps de base. A fortiori la s´erie de d´epart n'est pas B-r´eguli`ere pour tout B.

#### CHAPITRE 4. SÉRIES B-RÉGULIÈRES

EXEMPLE 57 : Nous avons rencontré la notion d'autocorrélation d'un mot en liaison avec les équations de Mahler au chapitre 3 (page 45) et nous avons alors montré comment on pouvait calculer à une précision donnée les séries génératrices  $f_{\gamma}(z)$  du nombre de mots d'autocorrélation  $10^{\ell}\gamma$  sur un alphabet de q lettres.

Toute autocorrélation est une écriture binaire d'entiers et on peut donc compacter toutes ces séries génératrices en une seule  $k(z) = \sum_{n \geq 0} k_n z^n$ , en notant  $k_n$  le nombre de mots d'autocorrélation l'écriture

binaire de n. Il est peu probable que cette série.

$$k(z) = 1 + qz + q(q-1)z^{2} + qz^{3} + q^{2}(q-1)z^{4} + q(q-1)z^{5} + qz^{7}$$
$$+ q(q+1)(q-1)^{2}z^{8} + q(q^{2}+1)z^{9} + q(q-1)z^{10} + qz^{15} + q^{2}(q+1)(q-1)^{2}z^{16} + \cdots,$$

soit 2-régulière, mais peut-être en est il ainsi de la série caractéristique de son support,

$$c(z) = 1 + z + z^2 + z^3 + z^4 + z^5 + z^7 + z^8 + z^9 + z^{10} + z^{15} + z^{16} + z^{17} + z^{18} + z^{19} + z^{21} + z^{31} + \cdots$$

Cependant A. Odlyzko et L. Guibas [41, p. 28] ont montré que le nombre d'autocorrélations de longueur  $\ell$ , qui est le coefficient de  $t^{\ell}$  dans la condensée Kc(t) de la série précédente, a un logarithme semblable à  $\ln^2 \ell$  quand  $\ell$  tend vers l'infini, ce qui est incompatible avec le comportement des coefficients d'une série rationnelle. Ainsi c(z) n'est pas 2-régulière.

**Proposition 37.** Toute série rationnelle en une indéterminée est la condensée d'une série B-régulière.

DÉMONSTRATION. Considérons une fraction rationnelle r(t) dont la suite des coefficients est définie par la récurrence minimale [13, chap. 4]

$$r_n + a_1 r_{n-1} + \dots + a_N r_{n-N} = 0$$

et les conditions initiales  $r_0, \ldots, r_{N-1}$ . Le *n*-ième terme de la série vaut  $r_n = \lambda C^n \gamma$ , en appelant C la matrice compagne

$$C = \begin{pmatrix} & & & -a_N \\ 1 & & -a_{N-1} \\ & \ddots & & \vdots \\ & & 1 & -a_1 \end{pmatrix},$$

 $\lambda$  la matrice ligne des conditions initiales et  $\gamma$  le premier vecteur de base,

$$\lambda = \begin{pmatrix} r_0 & r_1 & \cdots & r_{N-1} \end{pmatrix}, \quad \gamma = \begin{pmatrix} 1 \\ 0 \\ \vdots \\ 0 \end{pmatrix}.$$

Définissons maintenant une série B-régulière par la représentation linéaire dont les matrices carrées sont

$$A_0 = I_N, \quad A_1 = \dots = A_{B-1} = C,$$

et  $\lambda$ ,  $\gamma$  sont donnés ci-dessus. Cette représentation linéaire est évidemment standard et elle est réduite parce que la représentation  $(\lambda, C, \gamma)$  de r(t) est réduite. Le terme général de la suite B-régulière qu'elle définit est donné par

$$f_n = \lambda C^{\lambda(n)-z(n)} \gamma$$

en notant comme d'habitude  $\lambda(n)$  le nombre de chiffres de l'écriture de n en base B et aussi z(n) le nombre de 0 dans cette écriture. La série condensée, s(t), de f(z) a pour terme constant

$$s_0 = f_0 = r_0.$$

Pour ` ≥ 1, le coefficient de t ` dans s(t) vaut

$$\sum_{B^{\ell-1} \le n < B^{\ell}} r_{\ell-z(n)} = (B-1) \sum_{z=0}^{\ell-1} {\ell-1 \choose z} r_{\ell-z},$$

parce qu'un nombre dont l'´ecriture comporte z z´eros est constitu´e d'un chiffre de tˆete non nul, suivi d'un mot de ` − 1 chiffres parmi lesquels z sont des z´eros. La condens´ee s'exprime donc par

$$s(t) = r_0 + (B-1) \sum_{\ell \ge 1} t^{\ell} \sum_{z=0}^{\ell-1} {\ell-1 \choose z} r_{\ell-z}$$

$$= r_0 + (B-1) \sum_{k \ge 1} r_k \sum_{\ell \ge k} {\ell-1 \choose \ell-k} t^{\ell}$$

$$= r_0 + (B-1) \sum_{k \ge 1} r_k t^k \sum_{j \ge 0} {k+j-1 \choose j} t^j$$

$$= r_0 + (B-1) \sum_{k \ge 1} r_k \frac{t^k}{(1-t)^k}$$

$$= r_0 + (B-1) \left[ r \left( \frac{t}{1-t} \right) - r_0 \right]$$

$$= r \left( \frac{t}{1-t} \right) - (B-2) r_0.$$

Inversement la s´erie rationnelle r(u) est fonction de la condens´ee s(t),

$$r(u) = s\left(\frac{u}{1+u}\right) + (B-2)s_0,$$

et ceci montre comment obtenir s(t) comme s´erie condens´ee. Il suffit de d´efinir r(u) par cette formule et d'utiliser une repr´esentation lin´eaire r´eduite de r(u) pour construire une s´erie B-r´eguli`ere f(z) donn´ee par une repr´esentation lin´eaire standard et r´eduite.

Une autre id´ee pour se ramener `a des s´eries rationnelles en une ind´etermin´ee consiste `a employer comme Ch. Reutenauer les s´eries [\[62,](#page-230-14) p. 72]

$$\sum_{n\geq 0} (S, uw^n v) t^n.$$

Dans le contexte des s´eries r´eguli`eres, ceci am`ene `a consid´erer par exemple les s´eries (correspondant au cas o`u w est une chaˆıne de z´eros)

$$\sum_{n\geq 0} f_{B^n m+r} t^n.$$

Cependant la rationalit´e de ces s´eries extraites ne suffit pas `a caract´eriser la rationalit´e d'une s´erie et on n'obtient ainsi que des conditions n´ecessaires de r´egularit´e.

Exemple 58 : La s´erie

$$f(z) = \prod_{k \ge 0} \left( 1 + (k+1)z^{2^k} \right)$$

n'est pas 2-r´eguli`ere, car la s´erie traduction de X n≥0 (S, x<sup>n</sup> 1 )t n vaut

$$\sum_{n\geq 0} f_{2^n - 1} t^n = \sum_{n\geq 0} n! \, t^n$$

#### CHAPITRE 4. SERIES ´ B-REGULI ´ ERES `

et n'est pas rationnelle puisque ses coefficients ont une croissance trop rapide. Le mˆeme raisonnement est applicable `a toutes les s´eries

$$f(z) = \prod_{k \ge 0} \left( 1 + P(k)z^{B^k} \right),$$

o`u P est un polynˆome non constant. Nous retrouvons par cette m´ethode une partie de la proposition [26.](#page-86-1)

Ces r´esultats ne sont qu'une toute petite approche du comportement asymptotique des coefficients d'une s´erie r´eguli`ere et nous reprendrons ce sujet dans la troisi`eme partie.

#### <span id="page-101-0"></span>4.7 B-machines et s´eries B-automatiques

D´efinition 36. Les s´eries B-automatiques sont les s´eries B-r´eguli`eres qui ne prennent qu'un nombre fini de valeurs.

Allouche et Shallit [\[6,](#page-228-9) p. 168] ont montr´e que ce point de vue ´etait ´equivalent `a la d´efinition par substitution due `a Cobham [\[20\]](#page-228-11). Nous pr´ef´erons cette d´efinition qui met bien l'accent sur le fait que les s´eries B-automatiques ne sont que des cas particuliers de s´eries B-r´eguli`eres. D'ailleurs elles forment un sous-module du module des s´eries r´eguli`eres, qui est de plus stable par produit de Hadamard.

On peut aussi utiliser le point de vue m´ecaniste ; un B-automate consiste en un ensemble fini S, appel´e ensemble des ´etats, dans lequel est distingu´e un ´etat dit initial, la donn´ee de B applications de transition δ<sup>r</sup> de S dans lui-mˆeme, index´ees par les chiffres de l'´ecriture en base B, et enfin une application de sortie φ de S dans un ensemble A. Ici A est un anneau commutatif.

La suite (un) associ´ee au B-automate est d´efinie comme suit : partant de l'´etat initial, on applique successivement les transitions δ<sup>0</sup> , δ<sup>1</sup> , . . . , δ` , si l'entier n a pour ´ecriture en base B le mot ` · · · <sup>0</sup> (les poids forts sont `a gauche) ; ceci fournit un ´etat s de l'automate et u<sup>n</sup> est la valeur sur s de la fonction de sortie φ.

La traduction en termes de repr´esentation lin´eaire est imm´ediate. La dimension de la repr´esentation est le nombre d'´etats de l'automate et l'ensemble des indices est l'ensemble des ´etats S. La matrice A<sup>r</sup> est la matrice de l'application de transition δr, autrement dit ar,s,t = 1 si δr(s) = t et 0 sinon. Le vecteur colonne γ donne l'´etat initial : γ<sup>s</sup> = 1 si s est l'´etat initial et 0 sinon. Enfin le vecteur ligne λ fournit la fonction de sortie : λ<sup>t</sup> est la valeur de φ en t. Remarquons cependant que la repr´esentation obtenue n'est pas n´ecessairement standard.

Exemple 59 : La suite du pliage de papier est d´efinie comme suit [\[26\]](#page-229-12). On plie une bande de papier une infinit´e de fois et toujours dans le mˆeme sens. Ensuite on d´eplie la bande et l'on observe les plis. Ils peuvent ˆetre entrants ou sortants et en codant convenablement ces plis par 0 ou 1, on obtient une suite qui commence par 1101100. On peut consid´erer que 0 et 1 sont les deux ´el´ements de F2. Cette suite est 2-r´eguli`ere car elle satisfait la r´ecurrence

$$\begin{cases} u_{4k} = 1, \\ u_{4k+2} = 0, \\ u_{2k+1} = u_k. \end{cases}$$

Cette r´ecurrence donne tout de suite le 2-automate du pliage de papier, repr´esent´e sur la figure [4.7.](#page-102-0) En ordonnant les quatre ´etats par i < a < b < c, la repr´esentation lin´eaire est donn´ee par

$$A_0 = \begin{pmatrix} 0 & 0 & 0 & 0 \\ 1 & 0 & 0 & 0 \\ 0 & 1 & 1 & 0 \\ 0 & 0 & 0 & 1 \end{pmatrix}, \quad A_1 = \begin{pmatrix} 1 & 0 & 0 & 0 \\ 0 & 0 & 0 & 0 \\ 0 & 0 & 1 & 0 \\ 0 & 1 & 0 & 1 \end{pmatrix},$$

<span id="page-102-0"></span>FIGURE 4.7

La suite du pliage de papier est 2-automatique. On peut la calculer en utilisant le 2-automate ci-dessus. L'état initial i est indiqué par une flèche entrante. Si l'on cherche la valeur de la suite pour l'entier treize, d'écriture binaire 1101, on passe successivement par les états i, i, a, c et c en suivant les flèches étiquetées 1, 0, 1 et enfin 1. La fonction de sortie donne alors la valeur 0.

$$\lambda = \begin{pmatrix} 1 & 1 & 1 & 0 \end{pmatrix}, \quad \gamma = \begin{pmatrix} 1 \\ 0 \\ 0 \\ 0 \end{pmatrix}.$$

Jacob [45] a montré que l'on peut décider si un monoïde de matrices finiment engendré est fini. En particulier on peut décider si une série rationnelle à coefficients dans un corps est d'image finie, c'est-à-dire si ses coefficients sont pris dans un sous-ensemble fini. Il en résulte que l'on peut décider si une série régulière à coefficients dans un corps est automatique. Comme Jacob le fait remarquer le coût est prohibitif si la réponse est négative, mais presque acceptable si la série est automatique.

La preuve de ce théorème est trop longue et technique pour que nous l'exposions ici, mais nous allons expliquer l'idée sous-jacente sur un exemple, dans le cadre des séries régulières et en nous limitant au corps  $\mathbb{Q}$ , comme Berstel et Reutenauer [13, pp. 113–120]. Le point crucial est le lemme suivant.

**Lemme.** Soit  $\mathcal{M}$  un monoïde de matrices carrées d'ordre N à coefficients rationnels. On suppose qu'il n'existe pas de sous-espace propre de  $\mathbb{Q}^N$  stable par toutes les matrices de ce monoïde et que les valeurs propres des matrices de  $\mathcal{M}$  sont nulles ou des racines de l'unité. Alors  $\mathcal{M}$  est fini et de cardinal au plus  $(2N+1)^{N^2}$ .

Exemple 60 : La série génératrice u(z) de la suite  $(u_n)$  définie par la relation de récurrence

$$u_n = -u_{n-3} + u_{\lfloor n/2 \rfloor}$$

#### CHAPITRE 4. SERIES ´ B-REGULI ´ ERES `

et les conditions initiales

$$u_0 = 0, \quad u_1 = 1, \quad u_2 = 2,$$

satisfait l'´equation de Mahler

$$(1+z^3)u(z) = (1+z)u(z^2) + z(1+z).$$

Cette ´equation fournit l'expression

$$u(z) = \sum_{k \ge 0} \frac{1+z}{1+z^3} \cdots \frac{1+z^{2^k}}{1+z^{3\cdot 2^k}} z^{2^k},$$

ou encore

$$u(z) = (1 + z + z^2) \sum_{k,\ell \ge 0} \left( z^{(6\ell+1)2^k} - z^{(6\ell+3)2^k} \right).$$

La s´erie u(z) est donc 2-automatique comme produit d'un polynˆome et d'une s´erie 2-automatique. En utilisant sa matrice de Hankel, nous obtenons une repr´esentation r´eduite de dimension 5

$$A_0 = \left(\begin{array}{ccccc} 0 & 0 & 0 & 0 & 0 \\ 1 & 0 & 0 & 0 & 0 \\ 0 & 0 & 0 & 0 & 1 \\ 0 & 1 & 0 & 1 & 0 \\ 0 & 0 & 1 & 0 & 0 \end{array}\right), \quad A_1 = \left(\begin{array}{cccccc} 0 & 0 & 0 & 0 & 0 \\ 0 & 0 & 0 & 0 & 0 \\ 1 & 1 & 1 & 0 & 0 \\ 0 & -1 & -1 & -1 & 0 \\ 0 & 1 & 0 & 1 & 0 \end{array}\right),$$

$$\lambda = \left( \begin{array}{cccc} 0 & 0 & 1 & 0 & 1 \end{array} \right), \quad \gamma = \left( \begin{array}{c} 1 \\ 0 \\ 0 \\ 0 \\ 0 \end{array} \right).$$

Cette repr´esentation est construite en consid´erant successivement chaque colonne de la matrice comme dans la d´emonstration du th´eor`eme des r´ecurrences typiques (cf. page ). Partant de l'ensemble vide, nous d´efinissons une base de l'espace engendr´e par u(z) sous l'action des op´erateurs de section, en adjoignant les colonnes qui ne d´ependent pas des pr´ec´edentes et en notant les relations de d´ependance rencontr´ees, ce qui fournit les matrices A<sup>0</sup> et A1. Pour obtenir une repr´esentation lin´eaire qui traduit un 2-automate, il suffit de remplacer la d´ependance lin´eaire par l'´egalit´e. Nous trouvons ainsi un 2-automate `a treize ´etats,

$$A_0' = \left( \begin{array}{cccccccccccccccccccccccccccccccccccc$$

$$A_1' = \begin{pmatrix} 0 & 0 & 0 & 0 & 0 & 0 & 0 & 0 & 0 & 0$$

$$\lambda' = \left(\begin{array}{cccccccccccccccccccccccccccccccccccc$$

Pour prouver que la série est 2-automatique en utilisant la première représentation linéaire, nous tenons le raisonnement suivant. Par construction, il n'existe pas de sous-espace propre de  $\mathbb{Q}^5$  stable par  $A_0$  et  $A_1$  et donc par toutes les matrices du monoïde engendré. Si la série est 2-automatique, les valeurs propres des matrices de ce monoïde sont nulles ou des racines de l'unité car toute application dans un ensemble fini vérifie des équations de la forme  $f^r = f^s$  avec r < s (ici les valeurs propres de  $A_0$  et  $A_1$  sont 0, 1 et -1); nous pouvons donc affirmer dans ce cas que le monoïde engendré par  $A_0$  et  $A_1$  ne comporte pas plus de  $(2 \times 5 + 1)^{5^2} = 108347059433883722041830251$  matrices. Si le monoïde engendré n'était pas fini, l'algorithme proposé par Jacob amènerait à calculer environ ce nombre de matrices pour conclure. Dans le cas positif qui nous occupe, il demanderait cependant moins de calcul car il suffit de trouver le premier entier  $\ell$  tel que tous les produits de  $A_0$  et  $A_1$  de longueur  $\ell + 1$  soient des produits de longueur strictement plus petite. Ici ce premier entier, que Jacob appelle la largeur du monoïde par rapport au système générateur, est 6 et le calcul de 124 produits montre que le monoïde contient 38 matrices distinctes.

#### <span id="page-104-0"></span>4.8 Lemme de Fatou

Le lemme de Fatou, classique en théorie des séries rationnelles, se transpose aux séries B-régulières.

**Théorème 16.** Si  $\mathbb{A}$  est un anneau principal, dont le corps des fractions est  $\mathbb{K}$ , et f(z) une série  $(\mathbb{K}, B)$ -régulière de rang N à coefficients dans  $\mathbb{A}$ , alors f(z) est  $(\mathbb{A}, B)$ -régulière de rang N.

DÉMONSTRATION. Nous transposons la démonstration de [63, p. 30]. Si N est le rang de f(z), on peut trouver N colonnes linéairement indépendantes de la matrice de Hankel de f(z), qui correspondent disons à  $S_{u_1}f(z)$ ,  $S_{u_2}f(z)$ , ...,  $S_{u_N}f(z)$ . Comme ces colonnes sont indépendantes, on peut choisir certaines lignes,

#### CHAPITRE 4. SÉRIES B-RÉGULIÈRES

d'indices  $i_1, i_2, \ldots, i_N$ , qui vont donner une matrice K inversible de taille N. Pour un mot w, il existe une relation de dépendance

$$S_w f(z) = \sum_{j=1}^{N} \alpha_j(w) S_{u_j} f(z)$$

dans laquelle les  $\alpha_j(w)$  sont des éléments de  $\mathbb{K}$ . En ne retenant que les lignes d'indices  $i_1, i_2, \ldots, i_N$ , nous obtenons un système qui détermine les  $\alpha_j(w)$ ,

$$\begin{pmatrix} S_w f_1 \\ S_w f_2 \\ \vdots \\ S_w f_N \end{pmatrix} = K \begin{pmatrix} \alpha_1(w) \\ \alpha_2(w) \\ \vdots \\ \alpha_N(w) \end{pmatrix},$$

puisque K est inversible. Comme les  $S_w f_j$  sont des éléments de  $\mathbb{A}$ , les  $\alpha_j(w)$  sont des rationnels qui admettent tous un dénominateur commun, disons d, valable pour tous les w et tous les p, ce p ne dépendant que de la matrice p.

Ainsi le  $\mathbb{A}$ -module stable engendré par f(z) est inclus dans le  $\mathbb{A}$ -module libre de base les  $1/dS_{u_j}f(z)$ . Comme l'anneau est principal, un sous-module d'un module libre est libre et le  $\mathbb{A}$ -module engendré par les sections de f(z) est donc libre et admet une base  $g_1(z), g_2(z), \ldots$  ayant a priori moins de N éléments. Cependant cette  $\mathbb{A}$ -base est aussi une  $\mathbb{K}$ -base et elle comporte donc aussi N éléments. Il ne reste qu'à exprimer les matrices des opérateurs de section dans cette base pour obtenir une représentation linéaire de f(z), dont l'existence montre que f(z) est  $(\mathbb{A}, B)$ -régulière de rang N.

La démonstration précédente a l'inconvénient de ne pas être constructive et ce pour deux raisons a priori. La première est qu'il n'existe pas de borne pour la recherche d'une sous-matrice K. D'après les relations de récurrence typiques des séries régulières, il y a N colonnes indépendantes parmi les  $(B^{N+1}-1)/(B-1)$  premières colonnes de la matrice de Hankel. En effet la partie suffixielle associée à la série contient au pire un mot de longueur N et on peut donc borner le nombre de colonnes à considérer. Par contre il n'y a rien à espérer pour ce qui est des lignes, comme on s'en convainc aisément en multipliant f(z) par une grande puissance de z. La seconde raison tient à la recherche d'une base d'un sous-module d'un module libre sur un anneau principal. Si  $\mathcal{M}$  est un module de base  $e_1, e_2, \ldots, e_k$  et  $\mathcal{N}$  est un sous-module de  $\mathcal{M}$ , la technique consiste en dernier ressort à considérer les coordonnées sur  $e_1$  des éléments de  $\mathcal{N}$ ; on obtient ainsi des éléments de l'anneau qui forment un idéal et il faut déterminer un générateur de cet idéal. Ceci est généralement impossible parce qu'on ne peut pas considérer tous les éléments de  $\mathcal{N}$ . En pratique il y a cependant moyen de déterminer un base convenable.

EXEMPLE 61 : Nous avons déjà considéré (cf. page 71) la suite [43] qui à l'entier n, d'écriture binaire  $\tilde{n}=1\epsilon_{\ell}\cdots\epsilon_{1}\epsilon_{0}$ , associe le nombre  $s_{n}=\overline{1\epsilon_{\ell}\cdots\epsilon_{1}\epsilon_{0}}+\overline{1\epsilon_{\ell}\cdots\epsilon_{1}}+\cdots+\overline{1\epsilon_{\ell}}$  et nous en avons donné la représentation linéaire

$$A_0 = \begin{pmatrix} 0 & -2 & -2 & -4 \\ 1 & 3 & 2 & 4 \\ 0 & 0 & 1 & 0 \\ 0 & 0 & 0 & 1 \end{pmatrix}, \quad A_1 = \begin{pmatrix} 0 & 0 & 1 & 3 \\ 0 & 0 & -1 & -3 \\ 1 & 0 & -1/2 & -7/2 \\ 0 & 1 & 3/2 & 9/2 \end{pmatrix},$$

$$\lambda = \left(\begin{array}{ccc} 0 & 0 & 0 & 2 \end{array}\right), \quad \gamma = \left(\begin{array}{c} 1 \\ 0 \\ 0 \\ 0 \end{array}\right).$$

Cette représentation a été obtenue en tronquant la matrice de Hankel

$$\begin{pmatrix} 0 & 0 & 0 & 0 & 0 & 2 & 3 & 0 & 0 & 2 & 3 & 6 & 7 & 9 & 10 \\ 0 & 2 & 3 & 6 & 7 & 9 & 10 & 14 & 15 & 17 & 18 & 21 & 22 & 24 & 25 \\ 2 & 6 & 7 & 14 & 15 & 17 & 18 & 30 & 31 & 33 & 34 & 37 & 38 & 40 & 41 \\ 3 & 9 & 10 & 21 & 22 & 24 & 25 & 45 & 46 & 48 & 49 & 52 & 53 & 55 & 56 \\ 6 & 14 & 15 & 30 & 31 & 33 & 34 & 62 & 63 & 65 & 66 & 69 & 70 & 72 & 73 \\ 7 & 17 & 18 & 37 & 38 & 40 & 41 & 77 & 78 & 80 & 81 & 84 & 85 & 87 & 88 \\ 9 & 21 & 22 & 45 & 46 & 48 & 49 & 93 & 94 & 96 & 97 & 100 & 101 & 103 & 104 \\ 10 & 24 & 25 & 52 & 53 & 55 & 56 & 108 & 109 & 111 & 112 & 115 & 116 & 118 & 119 \\ 14 & 30 & 31 & 62 & 63 & 65 & 66 & 126 & 127 & 129 & 130 & 133 & 134 & 136 & 137 \\ 15 & 33 & 34 & 69 & 70 & 72 & 73 & 141 & 142 & 144 & 145 & 148 & 149 & 151 & 152 \\ 17 & 37 & 38 & 77 & 78 & 80 & 81 & 157 & 158 & 160 & 161 & 164 & 165 & 167 & 168 \\ 18 & 40 & 41 & 84 & 85 & 87 & 88 & 172 & 173 & 175 & 176 & 179 & 180 & 182 & 183 \\ 21 & 45 & 46 & 93 & 94 & 96 & 97 & 189 & 190 & 192 & 193 & 196 & 197 & 199 & 200 \\ 22 & 48 & 49 & 100 & 101 & 103 & 104 & 204 & 205 & 207 & 208 & 211 & 212 & 214 & 215 \\ 24 & 52 & 53 & 108 & 109 & 111 & 112 & 220 & 221 & 223 & 224 & 227 & 228 & 230 & 231 \\ \end{pmatrix}$$

à ses 15 premières lignes et en calculant les rangs des sous-matrices allant de la première colonne à la k-ième. On trouve successivement comme valeurs 1, 2, 3, 3, 4, 4, 4, 4, 4, 4, .... Ceci montre que la première, la seconde, la troisième et la sixième colonne sont indépendantes. Ainsi la série génératrice f(z) et ses sections  $S_0f(z)$ ,  $S_1f(z)$  et  $S_{10}f(z)$  sont indépendantes. Nous faisons alors l'hypothèse que la série est de rang 4 et nous calculons les sections des vecteurs de base, ce qui nous donne des relations plausibles et la représentation linéaire indiquée. Les différentes formules de récurrence sont ensuite validées en revenant à la définition de  $(s_n)$ . L'existence de cette représentation linéaire à coefficients rationnels montre que f(z) est  $(\mathbb{Q},2)$ -régulière de rang 4. Cependant f(z) est à coefficients entiers par construction et elle est donc  $(\mathbb{Z},2)$ -régulière de rang 4. Nous aimerions en fournir une représentation linéaire à coefficients entiers.

Pour trouver une représentation linéaire à coefficients entiers, nous cherchons d'abord une matrice K adéquate. Evidemment nous nous précipitons sur les colonnes de la matrice de Hankel qui correspondent à la  $\mathbb{Q}$ -base et nous extrayons les quatre premières lignes, qui ont le bon goût de fournir un mineur non nul,

$$\det K = \begin{vmatrix} 0 & 0 & 0 & 2 \\ 0 & 2 & 3 & 9 \\ 2 & 6 & 7 & 17 \\ 3 & 9 & 10 & 24 \end{vmatrix} = -4.$$

D'après la valeur de ce mineur les quatre séries g(z) = 1/4 f(z),  $g_0(z) = 1/4 S_0 f(z)$ ,  $g_1(z) = 1/4 S_1 f(z)$  et  $g_{10}(z) = 1/4 S_{10} f(z)$  engendrent un  $\mathbb{Z}$ -module qui contient le  $\mathbb{Z}$ -module stable défini par f(z). Les sections  $S_w f(z)$  pour  $w = \varepsilon$ , 0, 1, ..., 111 s'expriment en fonction de g(z),  $g_0(z)$ ,  $g_1(z)$  et  $g_{10}(z)$ ,

$$f(z) \begin{pmatrix} 4 \\ 0 \\ 0 \\ 0 \end{pmatrix}, \quad S_{0}f(z) \begin{pmatrix} 0 \\ 4 \\ 0 \\ 0 \end{pmatrix}, \quad S_{1}f(z) \begin{pmatrix} 0 \\ 0 \\ 4 \\ 0 \end{pmatrix},$$

$$S_{00}f(z) \begin{pmatrix} -8 \\ 12 \\ 0 \\ 0 \end{pmatrix}, \quad S_{01}f(z) \begin{pmatrix} -8 \\ 8 \\ 4 \\ 0 \end{pmatrix}, \quad S_{10}f(z) \begin{pmatrix} 0 \\ 0 \\ 0 \\ 4 \end{pmatrix}, \quad S_{11}f(z) \begin{pmatrix} 4 \\ -4 \\ -2 \\ 6 \end{pmatrix},$$

$$S_{000}f(z) \begin{pmatrix} -24 \\ 28 \\ 0 \\ 0 \end{pmatrix}, \quad S_{001}f(z) \begin{pmatrix} -24 \\ 24 \\ 4 \\ 0 \end{pmatrix}, \quad S_{010}f(z) \begin{pmatrix} -16 \\ 16 \\ 0 \\ 4 \end{pmatrix}, \quad S_{011}f(z) \begin{pmatrix} -12 \\ 12 \\ -2 \\ 6 \end{pmatrix},$$

#### CHAPITRE 4. SERIES ´ B-REGULI ´ ERES `

$$S_{100}f(z)$$
  $\begin{pmatrix} 0\\0\\-8\\12 \end{pmatrix}$ ,  $S_{101}f(z)$   $\begin{pmatrix} 4\\-4\\-10\\14 \end{pmatrix}$ ,  $S_{110}f(z)$   $\begin{pmatrix} 12\\-12\\-14\\18 \end{pmatrix}$ ,  $S_{111}f(z)$   $\begin{pmatrix} 16\\-16\\-16\\20 \end{pmatrix}$ .

Il est clair que le pgcd des premi`eres coordonn´ees est 4, ce qui nous am`ene `a prendre comme premier vecteur f(z) elle-mˆeme. De mˆeme pour le second vecteur nous utilisons S0f(z). Jusqu'ici il n'y a rien de neuf par rapport `a la base qui a fourni la repr´esentation lin´eaire. Apr`es avoir soustrait `a chaque vecteur une combinaison lin´eaire convenable de f(z) et S0f(z), nous obtenons des quadruplets qui ont leurs deux premi`eres coordonn´ees nulles et dont les deux autres coordonn´ees sont ´evidentes car f(z) et S0f(z) ont leurs deux derni`eres coordonn´ees nulles. Le pgcd des troisi`emes coordonn´ees est 2 et nous utilisons comme troisi`eme vecteur de base le vecteur S10f(z)−f(z)−S0f(z), qui r´ealise la valeur −2. En utilisant la matrice A1, nous obtenons −1/2 S1f(z) + 3/2 S10f(z) comme expression de ce vecteur dans l'ancienne base. Pour terminer il suffit de prendre S10f(z). Nous avons ainsi la matrice de changement de base

$$P = \left(\begin{array}{cccc} 1 & 0 & 0 & 0 \\ 0 & 1 & 0 & 0 \\ 0 & 0 & -1/2 & 0 \\ 0 & 0 & 3/2 & 1 \end{array}\right)$$

et la nouvelle repr´esentation lin´eaire

$$A_0' = \begin{pmatrix} 0 & -2 & -5 & -4 \\ 1 & 3 & 5 & 4 \\ 0 & 0 & 1 & 0 \\ 0 & 0 & 0 & 1 \end{pmatrix}, \quad A_1' = \begin{pmatrix} 0 & 0 & 4 & 3 \\ 0 & 0 & -4 & -3 \\ -2 & 0 & 10 & 7 \\ 3 & 1 & -9 & -6 \end{pmatrix},$$

$$\lambda' = \begin{pmatrix} 0 & 0 & 3 & 2 \end{pmatrix}, \quad \gamma' = \begin{pmatrix} 1 \\ 0 \\ 0 \\ 0 \end{pmatrix},$$

qui est `a coefficients entiers. Pour v´erifier la validit´e de ce r´esultat, il suffit de comparer les suites d´efinies par ces deux repr´esentations jusqu'au rang 2<sup>8</sup> − 1 = 257, d'apr`es le th´eor`eme d'´egalit´e page .

## <span id="page-108-0"></span>Chapitre 5

## R´ecurrences mahl´eriennes

Il est bien connu qu'une s´erie B-r´eguli`ere `a coefficients dans un corps fini v´erifie une ´equation de Mahler. En effet une s´erie B-r´eguli`ere est la premier ´el´ement d'une base de l'espace vectoriel stable par B-section qu'elle engendre. Le vecteur F(z) constitu´e des s´eries de cette base est solution de l'´equation F(z) = (A<sup>0</sup> + z A<sup>1</sup> + · · ·)F(z <sup>B</sup>), si A0, A1, . . . sont les matrices qui expriment les op´erateurs de section dans cette base. Par ´elimination, la premi`ere composante satisfait une ´equation de Mahler, disons scalaire. Ce point de vue g´eom´etrique r`egle tout et ne fournit rien. C'est pourquoi nous revenons sur la preuve de ce r´esultat de deux fa¸cons.

D'une part nous rendons effective la preuve qu'en donne Allouche [\[3,](#page-228-7) p. 253] et ceci permet de d´eterminer l'´equation de Mahler minimale de la s´erie `a une condition pr`es, qui n'a pu ˆetre encore lev´ee.

D'autre part une deuxi`eme preuve qui utilise l'arithm´etique d´evelopp´ee dans la premi`ere partie de ce travail, consiste `a introduire une classe d'op´erateurs, baptis´es B-rationnels, et qui sert d'interm´ediaire entre les s´eries rationnelles et les s´eries B-r´eguli`eres. Ces op´erateurs ont une ´ecriture fractionnaire, comme les s´eries rationnelles en une ind´etermin´ee. Pour celles-ci on en tire classiquement le fait que les coefficients d'une s´erie rationnelle v´erifient une r´ecurrence lin´eaire `a coefficients constants. Pour celles-l`a nous obtenons un r´esultat similaire qui conduit aux ´equations de Mahler.

Enfin la premi`ere m´ethode s'´etend aux anneaux par un calcul formel, qui pourrait a priori ˆetre illusoire et ne fournir que l'´equation triviale 0 = 0. En pratique il donne cependant une ´equation de Mahler non triviale pour toutes les s´eries B-r´eguli`eres `a coefficients dans un anneau commutatif rencontr´ees jusqu'ici.

#### <span id="page-108-1"></span>5.1 Equation minimale

Rappelons l'´enonc´e qui nous occupe ici.

Th´eor`eme 17. Une s´erie B-r´eguli`ere f(z) de rang N `a coefficients dans un corps K v´erifie une ´equation de Mahler (non triviale) homog`ene d'ordre au plus N.

Demonstration ´ . Nous reprenons la d´emonstration d'Allouche [\[3\]](#page-228-7). Soit g1(z), g2(z), . . . , g<sup>N</sup> (z) une base de l'espace vectoriel S stable par section engendr´e par f(z). L'´ecriture

$$g_j(z) = \sum_{0 \le r < B} z^r S_r g_j(z^B)$$

nous montre que les g<sup>j</sup> (z) appartiennent `a l'espace vectoriel sur K(z) engendr´e par les g<sup>j</sup> (z <sup>B</sup>). Par r´ecurrence, il en r´esulte que les g<sup>j</sup> (z B<sup>k</sup> ), j = 1 . . . N, k = 0 . . . N, sont tous dans l'espace vectoriel sur K(z) engendr´e

#### CHAPITRE 5. RÉCURRENCES MAHLÉRIENNES

par les  $g_j(z^{B^N})$ . Cet espace est de dimension N sur  $\mathbb{K}$ , car l'opérateur de Mahler est injectif, et donc de dimension au plus N sur  $\mathbb{K}(z)$ . Les N+1 séries f(z),  $f(z^B)$ , ...,  $f(z^{B^N})$ , qui sont des combinaisons linéaires à coefficients dans  $\mathbb{K}$  des  $g_j(z^{B^k})$ , sont dans cet espace et vérifient donc une relation de dépendance linéaire à coefficients dans  $\mathbb{K}(z)$ , c'est-à-dire une équation de Mahler non triviale homogène d'ordre au plus N.  $\square$ 

La connaissance d'une représentation linéaire de la série B-régulière f(z) détermine une équation de Mahler vérifiée par la série en calquant la démonstration que nous venons de rappeler. Précisément nous notons comme d'habitude la représentation  $A_0, \ldots, A_{B-1}, \lambda, \gamma$ , ce qui signifie implicitement que le vecteur colonne  $\gamma$  donne les coordonnées de f(z) dans une base  $g_1(z), \ldots, g_N(z)$  de l'espace stable par section engendré par f(z) et  $\lambda_j = g_j(0)$  pour  $j = 1 \ldots N$ . L'égalité

$$g_j(z) = \sum_{0 \le r \le B} z^r S_r g_j(z^B)$$

indique que les coordonnées de  $g_j(z)$  en fonction des  $g_k(z^B)$ , qui sont des polynômes en z, s'obtiennent en appliquant la matrice

$$U(z) = \sum_{0 \le r \le B} z^r A_r$$

au j-ième vecteur de la base canonique de  $\mathbb{K}^N$ . En particulier f(z) a pour coordonnées  $U(z)\gamma$  en fonction des  $g_k(z^B)$ . A dire vrai l'expression « coordonnées » n'est pas correcte car les  $g_j(z^B)$ , qui sont  $\mathbb{K}$ -indépendants, ne sont peut-être pas  $\mathbb{K}(z)$ -indépendants. En itérant le processus nous voyons que, en fonction des  $g_j(z^{B^N})$ , la série  $f(z^{B^N})$  s'exprime par le vecteur colonne  $\gamma$ , la série  $f(z^{B^{N-1}})$  s'exprime par  $U(z^{B^{N-1}})\gamma$ , ... la série f(z) s'exprime par  $U(z^{B^{N-1}})\cdots U(z)\gamma$ . Il suffit d'exhiber une relation de dépendance linéaire entre ces N+1 vecteurs colonnes de  $\mathbb{K}(z)^N$  pour obtenir une équation de Mahler.

Il est plus pertinent de ne pas considérer d'emblée la famille constituée de  $U(z^{B^{N-1}})\cdots U(z)\gamma$ , ...,  $U(z^{B^{N-1}})\gamma$  et  $\gamma$ , mais plutôt successivement les familles  $(\gamma)$ , puis  $(U(z)\gamma,\gamma)$ , ... jusqu'à la famille complète  $(U(z^{B^{N-1}})\cdots U(z)\gamma,\ldots,U(z^{B^{N-1}})\gamma,\gamma)$  en cherchant la première qui donne une relation de dépendance non triviale.

Proposition 38. L'algorithme équation\_de\_mahler appliqué à une représentation linéaire de dimension N fournit explicitement une équation de Mahler à coefficients polynomiaux comme annoncée dans le théorème précédent. Cette équation

$$c_0(z)f(z) + c_1(z)f(z^B) + \dots + c_N(z)f(z^{B^N}) = 0$$

a des coefficients  $c_k(z)$  nuls ou de degré inférieur à  $NB^N/(B-1)^2$ .

DÉMONSTRATION. Nous venons d'exposer comment procéder. La majoration des degrés résulte simplement des formules de Cramer.

EXEMPLE 62 : Considérons la suite  $(c(n))_{n\geq 0}$  des entiers naturels dont l'écriture en base 3 ne comporte pas le chiffre 1, rangés dans l'ordre croissant. On peut dire que les c(n) fournissent les numérateurs des extrémités gauches de l'ensemble triadique de Cantor [6, p. 186]. Cette série est  $(\mathbb{Z},2)$ -régulière et en utilisant les techniques du chapitre 4, nous trouvons une représentation linéaire réduite correspondant à la base c(z),  $S_1c(z)$  du  $\mathbb{Z}$ -module stable et donnée par

$$A_0 = \left(\begin{array}{cc} 3 & 6 \\ 0 & 1 \end{array}\right), \quad A_1 = \left(\begin{array}{cc} 0 & -3 \\ 1 & 4 \end{array}\right),$$

#### Algorithme ´equation de mahler

Entr´ee : une repr´esentation lin´eaire A0, . . . , AB−1, λ, γ de la s´erie (K, B)-r´eguli`ere f(z)

Sortie : une ´equation de Mahler lin´eaire non triviale v´erifi´ee par f(z)

- 1. poser v<sup>0</sup> = γ et F = {γ} ;
- 2. poser U(z) = X 0≤r<B z <sup>r</sup> A<sup>r</sup> ;
- 3. pour k de 1 `a N tant que F est une famille libre faire
  - (a) substituer z <sup>B</sup> `a z dans tous les ´el´ements de F ;
  - (b) augmenter F de l'´el´ement v<sup>k</sup> = U(z B<sup>k</sup> )U(z Bk−<sup>1</sup> )· · ·U(z)γ ;
- 4. exhiber une relation de d´ependance lin´eaire cmv<sup>0</sup> + cm−1v<sup>1</sup> + . . . + c0v<sup>m</sup> = 0 entre les ´el´ements de F = {v0, v1, . . . , vm},
- 5. renvoyer l'´equation c0(z)f(z) + c1(z)f(z <sup>B</sup>) + · · · + cm(z)f(z B<sup>m</sup> ) = 0 ; fin.

#### Figure 5.1

L'algorithme ´equation de mahler calcule une ´equation de Mahler satisfaite par une s´erie B-r´eguli`ere donn´ee par une repr´esentation lin´eaire.

$$\lambda = \begin{pmatrix} 0 & 2 \end{pmatrix}, \quad \gamma = \begin{pmatrix} 1 \\ 0 \end{pmatrix}.$$

Pour appliquer l'algorithme, nous introduisons d'abord

$$U(z) = A_0 + z A_1 = \begin{pmatrix} 3 & 6 - 3z \\ z & 1 + 4z \end{pmatrix}$$

et nous consid´erons

$$\gamma = \left( \begin{array}{c} 1 \\ 0 \end{array} \right), \quad U(z)\gamma = \left( \begin{array}{c} 3 \\ z \end{array} \right).$$

La matrice

$$\left(\begin{array}{cc} 1 & 3 \\ 0 & z \end{array}\right)$$

est de rang 2 et ne fournit pas d'´equation. Nous calculons alors

$$U(z^{2})U(z) = \begin{pmatrix} 9+6z-3z^{3} & 24+15z-3z^{2}-12z^{3} \\ z+3z^{2}+4z^{3} & 1+4z+10z^{2}+13z^{3} \end{pmatrix}$$

et nous formons la matrice dont les vecteurs colonnes sont γ, U(z 2 )γ et U(z 2 )U(z)γ,

$$\left(\begin{array}{ccc} 1 & 3 & 9+6z-3z^3 \\ 0 & z^2 & z+3z^2+4z^3 \end{array}\right).$$

Evidemment les colonnes v´erifient une relation de d´ependance essentiellement unique, dont les coefficients ´ sont dans l'ordre 3 + 6z <sup>2</sup> + 3z 4 , −(1 + 3z + 4z 2 ) et z. Ainsi c(z) v´erifie l'´equation

$$zc(z) - (1+3z+4z^2)c(z^2) + 3(1+z)^2c(z^4) = 0.$$

Num´eriquement, cette ´equation permet de calculer les premiers termes de la s´erie,

$$c(z) = 2z + 6z^{2} + 8z^{3} + 18z^{4} + 20z^{5} + 24z^{6} + 26z^{7} + 54z^{8} + 56z^{9} + 60z^{10} + 62z^{11} + 72z^{12} + \cdots$$

#### CHAPITRE 5. RECURRENCES MAHL ´ ERIENNES ´

Il n'y a pas de raison que l'´equation obtenue soit d'ordre exactement N, mˆeme avec une repr´esentation r´eduite.

Exemple 63 : Prenons la s´erie (Z,2)-r´eguli`ere qui admet la repr´esentation lin´eaire

$$A_0 = \begin{pmatrix} 1 & 1 & 1 \\ 0 & 0 & -1 \\ 0 & 0 & 1 \end{pmatrix}, \quad A_1 = \begin{pmatrix} 0 & 0 & 0 \\ 1 & 0 & -1 \\ 0 & 1 & 2 \end{pmatrix},$$
$$\lambda = \begin{pmatrix} 0 & 0 & 1 \end{pmatrix}, \quad \gamma = \begin{pmatrix} 1 \\ 1 \\ 0 \end{pmatrix}.$$

Nous obtenons l'´equation

$$z\left(2z^{4}-z^{2}+1\right)f(z)+\left(-4z^{6}-z^{5}+z^{3}-3z^{2}-1\right)f(z^{2})+\left(2z^{2}-z+1\right)\left(1+z^{2}\right)\left(z^{4}+1\right)f(z^{4})=0$$

dont les solutions sont donn´ees par

$$f(z) = t_1 + t_2 z + t_1 z^2 + (3t_2 - 2t_1) z^3 + t_1 z^4 + t_2 z^5 + (2t_2 - t_1) z^6 + (5t_2 - 4t_1) z^7 + t_1 z^8 + t_2 z^9 + t_1 z^{10} + \cdots$$

et forment un espace de dimension 2. L'´equation est d'ordre 2 alors que la s´erie est de rang 3.

Comme nous l'avons d´ej`a signal´e, le fait que les g<sup>j</sup> (z <sup>B</sup>) puissent ˆetre K(z)-d´ependants pose probl`eme. Si nous prenons la s´erie qui donne le nombre de coefficients impairs dans la n-i`eme ligne du triangle de Pascal [\[66\]](#page-230-15)

$$I(z) = \prod_{k \ge 0} \left(1 + 2 z^{2^k}\right)$$

et la s´erie, disons compl´ementaire,

$$P(z) = \frac{1}{(1-z)^2} - I(z),$$

les m´ethodes usuelles fournissent une repr´esentation lin´eaire r´eduite de dimension 3 pour P(z),

$$A_{0} = \begin{pmatrix} 0 & -2 & -4 \\ 1 & 3 & 4 \\ 0 & 0 & 1 \end{pmatrix}, \quad A_{1} = \begin{pmatrix} 2 & 0 & 0 \\ 0 & 0 & -2 \\ 0 & 1 & 3 \end{pmatrix},$$
$$\lambda = \begin{pmatrix} 0 & 0 & 1 \end{pmatrix}, \quad \gamma = \begin{pmatrix} 1 \\ 0 \\ 0 \end{pmatrix}.$$

Ici

$$g_1(z) = P(z) = \frac{1}{(1-z)^2} - I(z),$$

$$g_2(z) = S_0 P(z) = \frac{1+z}{(1-z)^2} - I(z)$$

et

$$g_3(z) = S_{10}P(z) = \frac{3+z}{(1-z)^2} - 2I(z).$$

Ces trois s´eries sont ind´ependantes sur Q, mais leur rang sur Q(z) ne vaut que 2. Du coup l'algorithme ne fournit pas l'´equation minimale de P(z), comme on pouvait l'esp´erer, mais un multiple de celle-ci. L'´equation minimale, ppcm des op´erateurs minimaux pour 1/(1 − z) 2 et I(z), est

$$z^{2}P(z) - [(1+z^{2})^{2} + z^{2}(1+2z)]P(z^{2}) + (1+z^{2})^{2}(1+2z^{2})P(z^{4}) = 0$$

alors que l'algorithme donne

$$z^{2}P(z) - (3z^{2} - z + 1)(z^{2} + z + 1)P(z^{2})$$

$$+ (4z^{2} + 11z^{4} + 2z^{8} + 6z^{6} + 3)P(z^{4}) - 2(2z^{4} + 1)(1 + z^{4})^{2}P(z^{8}) = 0.$$

On passe de l'une `a l'autre en multipliant `a gauche par 1 − 2 M.

Remarquons que s'il y une relation de d´ependance entre les g<sup>j</sup> (z B<sup>k</sup> ) (k fix´e) avec des coefficients dans K(z), il y en a aussi une entre les g<sup>j</sup> (z). La mˆeme astuce que pour les ´equations de Mahler le fait voir : l'application d'un op´erateur de section, ou plutˆot de tous les S<sup>w</sup> avec w de longueur k, fournit au moins une relation de d´ependance non triviale entre les g<sup>j</sup> (z).

Il faudrait donc ajouter dans l'algorithme un point 0. pour tester l'ind´ependance lin´eaire des g<sup>j</sup> (z) sur K(z). Cependant nous n'apercevons pas de proc´edure effective pour ´etudier cette ind´ependance et ceci explique l'apparition de l'hypoth`ese (H) dans l'´enonc´e suivant.

Hypoth`ese. Soit f(z) une s´erie (K, B)r´eguli`ere de rang N. Nous disons que f(z) satisfait l'hypoth`ese (H) si le sous-espace stable par section engendr´e par f(z) a mˆeme dimension sur K(z) que sur K.

Proposition 39. Soit f(z) une s´erie (K, B)-r´eguli`ere de rang N.

- 1. L'algorithme ´equation de mahler appliqu´e `a toute repr´esentation lin´eaire r´eduite de f(z) fournit la mˆeme ´equation E(z, M)f(z) = 0.
  - 2. L'´equation E(z, M)h(z) = 0 est l'´equation minimale de f(z), si l'hypoth`ese (H) est v´erifi´ee.
- 3. Pour une repr´esentation lin´eaire r´eduite et standard Ar, 0 ≤ r < B, λ, γ donn´ee, toutes les s´eries B-r´eguli`eres ´el´ements de l'espace K obtenu en faisant varier <sup>t</sup>λ dans Ker (tA<sup>0</sup> − I<sup>N</sup> ) sont solutions de cette ´equation.
- 4. Si f(z) v´erifie une ´equation de Mahler lin´eaire alors tous les ´el´ements de K v´erifient cette ´equation.
- 5. Dans l'hypoth`ese (H), l'´equation E(z, M)h(z) = 0 est minimale pour l'espace K, ce qui signifie que tout op´erateur P(z, M) qui s'annule sur K est multiple de E(z, M).

Demonstration ´ . D'apr`es un th´eor`eme de M.-P. Sch¨utzenberger [\[13,](#page-228-1) p.38], deux repr´esentations lin´eaires r´eduites sont semblables et les deux familles de vecteurs associ´ees `a ces repr´esentations par l'algorithme se d´eduisent l'une de l'autre par un automorphisme lin´eaire et v´erifient donc la mˆeme relation de d´ependance.

Si f(z) v´erifie une ´equation P(z, M)f(z) = 0 d'ordre K, les f(z B<sup>k</sup> ) s'expriment en fonction des g<sup>j</sup> (z B<sup>K</sup> ) par les vecteurs colonnes U(z BK−<sup>1</sup> )· · ·U(z B<sup>k</sup> )γ et l'´equation se traduit en une relation de d´ependance entre ces vecteurs. Celle que nous avons construite est la premi`ere de ce type donc N ≤ K. Nous venons d'utiliser le fait que N est le rang de f(z), car les g<sup>j</sup> (z B<sup>K</sup> ) forment une famille libre, ce qui garantit l'unicit´e de l'´ecriture.

Par construction l'´equation obtenue ne d´epend pas de λ, donc toutes les s´eries r´eguli`eres obtenues en faisant varier λ v´erifient cette ´equation.

L'´equation E(z, M)h(z) = 0 est minimale pour K puisqu'elle est minimale pour f(z) qui est ´el´ement de K.

#### CHAPITRE 5. RECURRENCES MAHL ´ ERIENNES ´

Il semble que l'espace S des solutions de l'´equation minimale de f(z), disons E(z, M)h(z) = 0, soit exactement K, mais nous n'avons pas trouv´e de d´emonstration de ce fait.

Exemple 64 : La s´erie 2-r´eguli`ere de rang 3,

$$f(z) = z + z^{2} + 2z^{3} + z^{4} + 5z^{5} + 2z^{6} + 7z^{7} + z^{8} + 9z^{9} + 5z^{10} + \cdots,$$

d´efinie par la repr´esentation lin´eaire r´eduite

$$A_0 = \begin{pmatrix} 1 & 1 & 0 \\ 0 & 1 & 1 \\ 0 & 0 & 1 \end{pmatrix}, \quad A_1 = \begin{pmatrix} 0 & 1 & 2 \\ 1 & 0 & 2 \\ 1 & 2 & 0 \end{pmatrix},$$

$$\lambda = \begin{pmatrix} 0 & 0 & 1 \end{pmatrix}, \quad \gamma = \begin{pmatrix} 1 \\ 0 \\ 0 \end{pmatrix},$$

a pour ´equation minimale

$$z^{3}h(z) + z^{2} (2z^{4} - 2z^{2} - z - 2) h(z^{2}) - (4z^{8} + 5z^{6} + z^{4} - 2z^{2} - 1) h(z^{4})$$
$$+ (4z^{8} + 2z^{4} - 1 - 6z^{12}) h(z^{8}) = 0.$$

L'espace des solutions de celle-ci est de dimension 1, ce qui est bien la dimension du sous-espace K des s´eries (Q,2)-r´eguli`eres obtenues en faisant varier <sup>t</sup>λ dans la droite propre de <sup>t</sup>A<sup>0</sup> relative `a la valeur propre triple 1.

<span id="page-113-0"></span>Exemple 65 : Le nombre de facteurs de longueur donn´ee de la suite de Thue-Morse [\[16,](#page-228-12) [25\]](#page-229-14) a une s´erie g´en´eratrice,

$$f(z) = 2z + 4z^2 + 6z^3 + 6z^4 + 8z^5 + 10z^6 + 12z^7 + 12z^8 + \cdots,$$

qui est (Z,2)-r´eguli`ere de rang 5 et admet la repr´esentation lin´eaire

$$A_0 = \begin{pmatrix} 0 & 0 & 0 & 0 & 0 \\ 1 & 0 & -1 & -2 & -2 \\ 0 & 0 & 1 & 0 & 0 \\ 0 & 1 & 1 & 3 & 2 \\ 0 & 0 & 0 & 0 & 1 \end{pmatrix}, \quad A_1 = \begin{pmatrix} 0 & 0 & 0 & 0 & -2 \\ 0 & 0 & 1 & 1 & 7 \\ 1 & 0 & -1 & -1 & -2 \\ 0 & 0 & -1 & -1 & -5 \\ 0 & 1 & 2 & 3 & 5 \end{pmatrix},$$

$$\lambda = \left( \begin{array}{cccc} 1 & 1 & 2 & 1 & 4 \end{array} \right), \quad \gamma = \left( \begin{array}{c} 1 \\ 0 \\ 0 \\ 0 \\ 0 \end{array} \right).$$

La matrice <sup>t</sup>A<sup>0</sup> admet les valeurs propres 0, 1 et 2 de multiplicit´es respectives 1, 3 et 1. Le sous-espace propre relatif `a 1 est de dimension 3, engendr´e par

$$e_1 = \begin{pmatrix} 1 \\ 1 \\ 0 \\ 1 \\ 0 \end{pmatrix}, \quad e_2 = \begin{pmatrix} 0 \\ 0 \\ 1 \\ 0 \\ 0 \end{pmatrix}, \quad e_3 = \begin{pmatrix} 0 \\ 0 \\ 0 \\ 0 \\ 1 \end{pmatrix}$$

et <sup>t</sup>λ = e<sup>1</sup> + 2 e<sup>2</sup> + 4 e3. L'espace K est donc engendr´e par f(z) et

$$g(z) = 1 - z^2 - 2z^3 - z^4 - 2z^5 - 3z^6 - 4z^7 - 3z^8 + \cdots$$

qui sont associ´ees `a ces deux vecteurs propres. L'´equation minimale de f(z) est

$$z \left(2 z^{6} - 2 z^{4} + 2 z^{2} - 1\right) \left(z^{2} - z + 1\right) h(z)$$

$$+ \left(-2 z^{11} - 2 z^{10} - 2 z^{9} + 4 z^{8} - 4 z^{7} - 4 z^{6} + 3 z^{5} + 3 z^{4} - 6 z^{3} + z^{2} + z + 1\right) h(z^{2})$$

$$+ \left(4 z^{13} - 4 z^{12} + 8 z^{11} - 4 z^{10} + 4 z^{9} + 4 z^{7} - 4 z^{6} + 8 z^{5} - 5 z^{4} + 8 z^{3} - 6 z^{2} + 4 z - 3\right) h(z^{4})$$

$$- 2 \left(2 z^{3} - 2 z^{2} + 2 z - 1\right) \left(z^{4} + 1\right)^{2} h(z^{8}) = 0$$

et les solutions, donn´ees par

$$h(z) = t_1 + t_2 z + (2t_2 - t_1) z^2 + (3t_2 - 2t_1) z^3 + (3t_2 - t_1) z^4 + (4t_2 - 2t_1) z^5 + (5t_2 - 3t_1) z^6 + \cdots,$$

forment un espace de dimension 2, qui est exactement l'espace K.

Exemple 66 : La s´erie

$$f(z) = 1 + \sum_{k \ge 0} z^{2^k} \prod_{0 \le \ell < k} \left( 1 + 3z^{2^\ell} \right)$$

est 2-r´eguli`ere de rang 2 et admet la repr´esentation lin´eaire

$$A_0 = \begin{pmatrix} 1 & 0 \\ 0 & 1 \end{pmatrix}, \quad A_1 = \begin{pmatrix} 0 & 0 \\ 1 & 3 \end{pmatrix},$$

$$\lambda = \begin{pmatrix} 1 & 1 \end{pmatrix}, \quad \gamma = \begin{pmatrix} 1 \\ 0 \end{pmatrix}.$$

L'algorithme fournit l'´equation

$$zh(z) - (1+z+3z^2)h(z^2) + (1+3z^2)h(z^4) = 0,$$

dont l'espace des solutions est de dimension 2 engendr´e par 1 et f(z). Evidemment 1 v´erifie l'´equation h(z) − h(z 2 ) = 0. D'ailleurs l'op´erateur minimal de f(z),

$$z - (1 + z + 3z^2)M + (1 + 3z^2)M^2$$

se factorise en

$$[z - (1+3z^2)M][1-M].$$

Nous voyons que l'´equation minimale d'un ´el´ement de K n'est pas n´ecessairement E(z, M)h(z) = 0.

#### <span id="page-114-0"></span>5.2 Op´erateurs B-rationnels

Nous reprenons maintenant le lien entre s´eries B-r´eguli`eres et ´equation de Mahler par une autre voie, en introduisant une alg`ebre d'op´erateurs A[[z, M]] et une sous-alg`ebre naturelle de celle-ci, constitu´ee des op´erateurs B-rationnels. Cette sous-alg`ebre explique bien l'apparition de l'op´erateur de Mahler dans l'´etude des s´eries B-r´eguli`eres.

#### <span id="page-114-1"></span>5.2.1 Alg`ebre des s´eries en z et M

Consid´erons une s´erie

$$\sum_{k\geq 0} c_k(z) M^k,$$

#### CHAPITRE 5. RECURRENCES MAHL ´ ERIENNES ´

dans laquelle les c<sup>k</sup> sont des s´eries formelles `a coefficients dans A. Si f est une s´erie formelle de valuation ωz(f) strictement positive, la s´erie

$$\sum_{k\geq 0} c_k(z) f(z^{B^k})$$

converge dans A[[z]] car le terme d'indice k a une valuation sup´erieure `a Bkωz(f). La s´erie propos´ee d´efinit donc un op´erateur lin´eaire F sur zA[[z]]. Si de plus la s´erie

$$\sum_{k\geq 0} c_k(z)$$

converge dans A[[z]], alors en ´ecrivant f = f(0) + g(z) avec ωz(g) > 0 pour f ∈ A[[z]], nous avons pour tout K

$$\sum_{k=0}^{K} c_k(z) M^k f = f(0) \sum_{k=0}^{K} c_k(z) + \sum_{k=0}^{K} c_k(z) M^k g$$

ce qui montre que la s´erie donn´ee converge en f. Ainsi F est d´efini sur A[[z]]. Inversement si F est d´efini sur A[[z]], en appliquant F `a 1, nous voyons que la s´erie

$$\sum_{k\geq 0} c_k(z)$$

est convergente.

Proposition 40. Soit (ck)k∈<sup>N</sup> une suite de s´eries formelles. La s´erie

$$\sum_{k\geq 0} c_k(z) M^k$$

converge simplement sur zA[[z]]. Elle converge simplement sur A[[z]] si et seulement si la s´erie

$$\sum_{k\geq 0} c_k(z)$$

est convergente dans A[[z]].

Proposition 41. Il y a unicit´e de l'´ecriture d'un op´erateur lin´eaire de zA[[z]] sous la forme

$$\sum_{k\geq 0} c_k(z) M^k.$$

Demonstration ´ . Supposons que

$$\sum_{k\geq 0} c_k(z) M^k = 0.$$

L'application de cet op´erateur `a z <sup>n</sup> avec n ≥ 1 donne l'´egalit´e

$$\sum_{k\geq 0} c_k(z) z^{B^k n} = 0,$$

ce qui montre que les coefficients de c<sup>0</sup> d'indice strictement plus petit que Bn sont nuls. Comme n peut ˆetre choisi aussi grand que l'on veut, c<sup>0</sup> est nul. En recommen¸cant le raisonnement on conclut que tous les c<sup>k</sup> sont nuls.

Il n'est pas difficile de voir que les op´erateurs sommes des s´eries que nous ´etudions forment une sous-alg`ebre de EndA(zA[[z]]). De plus l'unicit´e de l'´ecriture permet de parler de la valuation (par rapport `a M) d'un tel op´erateur.

D´efinition 37. La sous-alg`ebre de EndA(zA[[z]]) constitu´ee des op´erateurs sommes des s´eries

$$\sum_{k\geq 0} c_k(z) M^k.$$

sera not´ee A[[z, M]].

La valuation, ωM(F) ∈ [0, +∞], d'un F ∈ A[[z, M]] est le premier indice k tel que c<sup>k</sup> 6= 0.

Cette notation A[[z, M]] n'est pas standard parce que M n'est pas une ind´etermin´ee mais elle ne pose pas de probl`eme grˆace `a l'unicit´e de l'´ecriture. La d´efinition de A[[z, M]] ´etant pos´ee, il ne nous reste plus qu'`a d´erouler les propri´et´es comme on le fait classiquement pour l'alg`ebre des s´eries formelles. Avec la notion de valuation, nous obtenons l'´enonc´e classique sur l'int´egrit´e.

Proposition 42. Si A est int`egre, l'alg`ebre A[[z, M]] est sans diviseurs de 0.

Etudions la convergence des s´eries dans A[[z, M]].

#### Proposition 43. Soit

$$\sum_{n\geq 0} U_n$$

une s´erie `a termes dans A[[z, M]]. La s´erie converge simplement sur zA[[z]] si et seulement si la s´erie

$$\sum_{n\geq 0} U_n z$$

converge dans A[[z]]. C'est en particulier le cas si la suite

$$(\omega_M(U_n))_{n\geq 0}$$

tend vers l'infini avec n.

La s´erie converge simplement sur A[[z]] si et seulement si la s´erie

$$\sum_{n\geq 0} U_n 1$$

converge dans A[[z]].

Demonstration ´ . Supposons la condition v´erifi´e et soit f ∈ A[[z]] de valuation ωz(f) strictement positive. Le fait que

$$\sum_{n\geq 0} U_n f(z)$$

converge se traduit par

$$\lim_{n \to +\infty} \omega_z(U_n f) = +\infty.$$

L'in´egalit´e

$$\omega_z(U_n f) \ge \omega_z(U_n z),$$

donne l'´equivalence de l'´enonc´e, puisque la convergence doit en particulier ˆetre v´erifi´ee sur z. La condition suffisante est ´evidente grˆace `a l'in´egalit´e

$$\omega_z(U_n z) \ge B^{\omega_M(U_n)}$$
.

Le second cas est aussi simple.

#### CHAPITRE 5. RECURRENCES MAHL ´ ERIENNES ´

Exemple 67 : La s´erie

$$\sum_{n\geq 0} M^n$$

converge sur zA[[z]], mais pas sur A[[z]]. Sa somme est un op´erateur F d´efini sur zA[[z]] et A est l'inverse de 1 − M. Plus pr´ecis´ement 1 − M est d´efini sur A[[z]] et la s´erie fournit son inverse `a gauche, (1 − M) −1 , d'apr`es les ´egalit´es

$$\left(\sum_{n\geq 0} M^n\right) (1-M)f = f \quad \text{pour } f \in \mathbb{A}[[z]],$$

$$(1-M)\left(\sum_{n\geq 0}M^n\right)f=f \quad \text{pour } f\in z\mathbb{A}[[z]].$$

Exemple 68 : L'op´erateur

$$A = zM \sum_{n \ge 0} M^n$$

v´erifie

$$1 - A = 1 - zM[1 - M]^{-1} = [1 - (1 + z)M][1 - M]^{-1};$$

la s´erie

$$\sum_{n\geq 0} [(1+z)M]^n = \sum_{n\geq 0} (1+z)\cdots (1+z^{B^{n-1}})M^n$$

converge sur zA[[z]] et 1 − (1 + z)M est inversible sur zA[[z]], mais pas sur A[[z]] puisque

$$[1 - (1+z)M] \prod_{n \ge 0} (1+z^{B^n}) = 0,$$

et

$$(1-A)^{-1} = [1-M][1-(1+z)M]^{-1}$$
$$= [1-M]\sum_{n\geq 0} (1+z)\cdots (1+z^{B^{n-1}})M^n$$
$$= 1+\sum_{n\geq 1} z(1+z^B)\cdots (1+z^{B^{n-1}})M^n.$$

D´efinition 38. Un F ∈ A[[z, M]] est quasi-inversible s'il est somme d'une s´erie X k≥1 ck(z)M<sup>k</sup> telle que

- 1. la s´erie X k≥1 ck(z) converge ;
- 2. ck(0) = 0 pour tout k ≥ 1.

Proposition 44. Les op´erateurs quasi-inversibles forment un id´eal `a gauche de A[[z, M]].

Demonstration ´ . En effet par multiplication `a gauche, les valuations des coefficients augmentent.

Proposition 45. Si A est quasi-inversible, il est d´efini sur tout A[[z]], l'op´erateur 1 − A est inversible, la s´erie

$$\sum_{n\geq 0} A^n$$

converge simplement sur A[[z]] et sa somme est l'inverse de 1 − A.

Demonstration ´ . Le fait que A soit partout d´efini r´esulte de la condition sur la convergence de la s´erie des coefficients. D'autre part A a une valuation plus grande que 1, et A<sup>n</sup> a donc une valuation plus grande que n, ce qui assure la convergence de la s´erie g´eom´etrique P <sup>n</sup>≥<sup>0</sup> <sup>A</sup><sup>n</sup> sur <sup>z</sup>A[[z]]. La condition sur les valuations des ck(z) montre qu'il y aussi convergence sur A[[z]].

Exemple 69 : L'op´erateur A = (z + · · · + z B−1 )M est quasi-inversible. De

$$[1-A]\frac{1}{1-z} = \frac{1}{1-z} - \frac{z + \dots + z^{B-1}}{1-z^B} = \frac{1}{1-z^B},$$

nous tirons

$$\frac{1}{1-z} = \sum_{n \ge 0} [(z + \dots + z^{B-1})M]^n \frac{1}{1-z^B}$$

c'est-`a-dire

$$\frac{1}{1-z} = \sum_{n\geq 0} (z+\cdots+z^{B-1})(z^B+\cdots+z^{B(B-1)})\cdots(z^{B^{n-1}}+\cdots+z^{B^{n-1}(B-1)})\frac{1}{1-z^{B^{n+1}}},$$

ce qui exprime la classification des entiers naturels suivant le rang, n, du 0 de plus faible poids dans leur ´ecriture en base B.

Exemple 70 : Nous avons vu que la r´esolution d'une ´equation de Mahler

$$c_0(z)f(z) + c_1(z)f(z^B) + \dots + c_N(z)f(z^{B^N}) = b(z),$$

avec c0(z) 6= 0, se ram`ene quand il y a des solutions `a une ´equation disons r´eduite

$$C_0(z)F(z) + z^{\lambda_1}C_k(z)F(z^B) + \dots + z^{\lambda_N}F(z^{B^N}) = E(z)$$

et `a l'application d'un op´erateur contractant. Une autre fa¸con d'´enoncer ceci est de remarquer que l'´equation r´eduite s'´ecrit

$$\[1 + z^{\lambda_1} \frac{C_k(z)}{C_0(z)} M + \dots + z^{\lambda_N} \frac{C_N(z)}{C_0(z)} M^N \] F(z) = \frac{B(z)}{C_0(z)},\$$

ce qui fournit la solution sous la forme

$$F(z) = \left[1 + z^{\lambda_1} \frac{C_k(z)}{C_0(z)} M + \dots + z^{\lambda_N} \frac{C_N(z)}{C_0(z)} M^N\right]^{-1} \frac{B(z)}{C_0(z)}$$

car l'op´erateur

$$z^{\lambda_1} \frac{C_k(z)}{C_0(z)} M + \dots + z^{\lambda_N} \frac{C_N(z)}{C_0(z)} M^N$$

est quasi-inversible. En effet c'est un polynˆome en M et les λ<sup>k</sup> sont strictement positifs.

#### <span id="page-118-0"></span>5.2.2 Op´erateurs B-rationnels

La sous-alg`ebre qui nous int´eresse s'obtient en traduisant les s´eries rationnelles en op´erateurs via la num´eration en base B. En appliquant les op´erateurs ainsi d´efinis `a des polynˆomes, nous retrouverons les s´eries B-r´eguli`eres.

D´efinition 39. Nous notons σ l'application lin´eaire de AhhX ii dans A[[z, M]] d´efinie comme suit :

$$\overline{\sigma}x_r = z^r M, \quad 0 \le r < B,$$

σuv = σv σu pour u, v ∈ X <sup>∗</sup> .

et, si 
$$S \in A\langle\langle \mathcal{X} \rangle\rangle$$
,

$$\overline{\sigma}S(z,M) = \sum_{w \in \mathcal{X}^*} (S,w)\overline{\sigma}w.$$

#### CHAPITRE 5. RÉCURRENCES MAHLÉRIENNES

La définition est correcte car cette dernière série est convergente dans  $\mathbb{A}[[z,M]]$  et définit un opérateur sur  $z\mathbb{A}[[z]]$ . Remarquez que  $\overline{\sigma}$  est un antihomomorphisme (dans la deuxième égalité, il y a transposition de u et v); c'est un choix arbitraire. Il tient à ce que, dans l'écriture en base B des entiers naturels, nous considérons que le premier chiffre est le chiffre de poids faible. Un exemple fera vite comprendre l'intérêt de  $\overline{\sigma}$  dans le contexte qui nous occupe.

EXEMPLE 71 : Si w est le développement binaire de l'entier dix-huit : w = 18 = 10010, ce que nous préférons écrire  $w = x_1 x_0 x_0 x_1 x_0$ , nous obtenons l'opérateur M z M M Z M et la relation  $M z = z^2 M$  donne successivement

$$\overline{\sigma}w = M zM M M zM$$

$$= M zM M z^2 M M$$

$$= \cdots$$

$$= z^{18} M M M M M$$

Ce phénomène est général et

$$\overline{\sigma}w = z^{\bar{w}} M^{|w|}.$$

en notant, rappelons le,  $\bar{w}$  la valeur du mot w dans la base B et |w| sa longueur.

**Proposition 46.** Les  $\overline{\sigma}S$  avec  $S \in A(\langle \mathcal{X} \rangle)$  sont exactement les

$$\sum_{k>0} c_k(z) M^k \quad avec \ c_k = 0 \ ou \ \deg c_k < B^k.$$

DÉMONSTRATION. En effet un mot

$$w = x_{r_{k-1}} \cdots x_{r_0}$$

donne par  $\overline{\sigma}$  le terme

$$\overline{\sigma}w = z^{r_0 + r_1 B + \dots + r_{k-1} B^{k-1}} M^k$$

et inversement en décomposant l'exposant de z en base B on retrouve le mot  $w \in \mathcal{X}^*$ . L'unicité de l'écriture en base B et l'unicité de l'écriture dans  $\mathbb{A}[[z,M]]$  montrent qu'un  $F \in \mathbb{A}[[z,M]]$  a au plus un antécédent  $S \in A(\langle \mathcal{X} \rangle)$  par  $\overline{\sigma}$ .

**Théorème 18.** L'application linéaire  $\overline{\sigma}$  induit un isomorphisme de  $A\langle\langle\mathcal{X}\rangle\rangle$  sur son image.

Parmi tous les opérateurs de  $\mathbb{A}[[z, M]]$  nous n'utiliserons que les images des séries rationnelles.

**Définition 40.** Un opérateur  $F \in \operatorname{End}_{\mathbb{A}}(\mathbb{A}[[z]])$  est  $(\mathbb{A}, B)$ -rationnel s'il est l'image par  $\overline{\sigma}$  d'une série rationnelle  $S \in A^{\operatorname{rat}}(\langle \mathcal{X} \rangle)$ .

Regardons quelques opérateurs  $(\mathbb{Z}, B)$ -rationnels, images de séries  $\mathbb{Z}$ -rationnelles rencontrées dans la littérature.

Exemple 72 : Si

$$S = \sum_{w \in \varepsilon + \mathcal{X}_{\perp} \mathcal{X}^*} \bar{w}w,$$

son image par  $\overline{\sigma}$  est

$$F = \sum_{n>0} nz^n M^{\lambda_B(n)},$$

parce que chaque mot  $w \in \varepsilon + \mathcal{X}_+ \mathcal{X}^*$  est l'écriture d'exactement un entier n. Nous avons alors  $\bar{w} = n$  et l'exposant de M dans le monône correspondant à w est la longueur de  $w = \tilde{n}$ , qui vaut  $\lambda_B(n)$ .

Exemple 73 : L'op´erateur associ´e `a la s´erie

$$S' = \sum_{w \in \mathcal{X}^*} \bar{w}w$$

est

$$F' = \left[ \sum_{n \ge 0} n z^n M^{\lambda_B(n)} \right] [1 - M]^{-1},$$

parce que tous les mots 0 · · · 0˜n ont pour valeur n.

Exemple 74 : L'image de

$$T = \sum_{w \in \varepsilon + \mathcal{X}_{+} \mathcal{X}^{*}} B^{|w|} w,$$

par σ est

$$G = \sum_{n \ge 0} z^n (BM)^{\lambda_B(n)}$$

et celle de

$$T' = \sum_{w \in \mathcal{X}^*} B^{|w|} w,$$

par σ est

$$G' = \left[\sum_{n \ge 0} z^n (BM)^{\lambda_B(n)}\right] [1 - BM]^{-1}.$$

Les s´eries B-r´eguli`eres correspondent aux s´eries rationnelles `a support dans ε + X+X ∗ et nous sommes donc amen´es `a imposer une contrainte similaire aux op´erateurs.

D´efinition 41. Une s´erie U ∈ AhhX ii est dite B-propre si le coefficient (U, w) est nul d`es que w commence par la lettre x0.

Un op´erateur F ∈ A[[z, M]] est B-propre s'il est l'image d'une s´erie B-propre par σ.

Th´eor`eme 19. Une s´erie f ∈ A[[z]] est (A, B)-r´eguli`ere si et seulement si elle est l'image de 1 par un op´erateur B-rationnel B-propre, qui est alors unique.

Demonstration ´ . A la s´erie ` f(z) = X n f<sup>n</sup> z n sont associ´es la s´erie rationnelle S = X n fnn˜ `a support dans

$$\varepsilon + \mathcal{X}_{+}\mathcal{X}^{*}$$
 et l'opérateur *B*-rationnel *B*-propre  $F = \sum_{n} f_{n} z^{n} M^{\lambda(n)}$ .

Le th´eor`eme a pour corollaire imm´ediat la proposition suivante.

Proposition 47. L'image d'une s´erie B-r´eguli`ere par un op´erateur B-rationnel est elle-mˆeme B-r´eguli`ere, dans la mesure o`u cette image existe.

La restriction sur l'existence de l'image provient du fait que les op´erateurs ne sont pas tous d´efinis sur les constantes. L'existence est assur´ee si l'op´erateur est B-propre ou si la s´erie a une valuation non nulle.

Exemple 75 : L'op´erateur B-rationnel associ´e `a la s´erie caract´eristique du langage U = ε + X+X ∗ est

$$Z(z, M) = 1 + [1 - (1 + z + \dots + z^{B-1})M]^{-1}[z + \dots + z^{B-1}]M.$$

Il fournit la s´erie B-r´eguli`ere

$$\zeta(z) = Z(z, M).1 = \frac{1}{1 - z}.$$

#### CHAPITRE 5. RECURRENCES MAHL ´ ERIENNES ´

Exemple 76 : Avec B = 2 et Uˇ = ε − x1{x<sup>0</sup> + x1} ∗ , nous obtenons l'op´erateur

$$T(z,M) = 1 - [1 - (1-z)M]^{-1}zM = 1 - \sum_{k \ge 0} [(1-z)M]^k zM$$

et la s´erie de Thue-Morse

$$t(z) = 1 - \sum_{k \ge 0} (1 - z)(1 - z^2) \cdots (1 - z^{2^{k-1}}) z^{2^k} = \prod_{k=0}^{+\infty} (1 - z^{2^k}).$$

Exemple 77 : Pour tout polynˆome p ∈ A[t0, · · · , tB−1], la s´erie

$$S = \sum_{w} p(|w|_{x_0}, \cdots, |w|_{x_{B-1}})w$$

est rationnelle [\[13,](#page-228-1) p. 22]. La multiplication `a droite par X<sup>+</sup> permet de d´efinir des s´eries B-propres

$$\sum_{w \in \mathcal{X}_{+}} p(|w|_{x_{0}}, |w|_{x_{1}} - 1 \cdots, |w|_{x_{B-1}} - 1)w$$

et nous constatons que, pour tout polynˆome q ∈ A[t0, · · · , tB−1], la s´erie

$$\sum_{n\geq 1} q(|\tilde{n}|_{x_0}, \cdots, |\tilde{n}|_{x_{B-1}}) z^n$$

est B-r´eguli`ere. Par exemple, avec B = 2 et

$$G = x_1(\mathcal{X}^* x_0 \mathcal{X}^* - \mathcal{X}^* x_1 \mathcal{X}^*) = \sum_{w} (|w|_{x_0} - |w|_{x_1}) x_1 w,$$

nous obtenons ainsi la s´erie (Z,2)-r´eguli`ere

$$g(z) = \sum_{n \ge 0} (|\tilde{n}|_{x_0} - |\tilde{n}|_{x_1} + 1)z^n = \frac{1}{1 - z} \sum_{k=0}^{+\infty} z^{2^{k+1}} \frac{1 - z^{2^k}}{1 + z^{2^k}}.$$

Exemple 78 : La s´erie rationnelle

$$\sum_{n\geq 1, m\geq 0} nx_1^n x_0^m = x_1^* x_1 x_1^* x_0^*$$

est B-propre. Son image par σ est

$$\sum_{n\geq 1, m\geq 0} nz^{B^m(B^n-1)} M^{n+m}.$$

En appliquant cet op´erateur `a 1 ou, plus g´en´eralement, `a z k , nous obtenons les s´eries B-r´eguli`eres

$$\sum_{n\geq 1, m\geq 0} nz^{B^m(B^n-1)}$$

et

$$\sum_{n\geq 1, m\geq 0} nz^{(k+1)B^{n+m} - B^m}.$$

Exemple 79 : Notons ˇw le mot miroir du mot w ∈ X . On sait [\[13,](#page-228-1) p. 46] que, si la s´erie S ∈ AhhX ii est rationnelle, la s´erie miroir

$$\check{S} = \sum_{w} (S, w) \check{w}$$

est aussi rationnelle. En partant de

$$S = \varepsilon + \mathcal{X}_{+}\mathcal{X}^{*},$$

nous trouvons que

$$\overline{\sigma}\check{S}1 = \sum_{n \ge 0} r_B(n) z^n$$

est B-r´eguli`ere en notant rB(n) la valeur du miroir de l'´ecriture de n en base B (si B = 2 et n = 18 alors n˜ = 1010 et r2(n) = 0101 = 5).

#### <span id="page-122-0"></span>5.2.3 Ecriture fractionnaire des op´erateurs B-rationnels

Th´eor`eme 20. Soient K un corps commutatif et F un op´erateur B-rationnel `a coefficients dans K ; il existe un couple (P, Q) d'´el´ements de K[z, M] tel que

$$QF = P$$

avec

$$Q \neq 0$$
 et  $\omega_M(Q) = 0$ .

Demonstration ´ . Le raisonnement est bas´e sur la propri´et´e de clˆoture des s´eries rationnelles. Il suffit de montrer que l'ensemble des op´erateurs F qui ont cette propri´et´e contient les polynˆomes en z et M, est stable par somme, produit et quasi-inverse (ainsi que par multiplication externe, mais c'est ´evident).

Pour les polynˆomes, il suffit de prendre Q = 1.

En ce qui concerne une somme F + F 0 , si QF = P et Q<sup>0</sup>F <sup>0</sup> = P <sup>0</sup> avec les conditions ad´equates, soit Q˜ = ppcm(Q, Q<sup>0</sup> ) = UQ = U <sup>0</sup>Q<sup>0</sup> ; l'´ecriture

$$\tilde{Q}(F+F') = UQF + U'Q'F' = UP + U'P'$$

montre que Q˜ convient car sa valuation est nulle comme celles de Q et Q<sup>0</sup> .

De mˆeme pour un produit F F<sup>0</sup> , si Q¯ = ppcm(P, Q<sup>0</sup> ) = V P = V <sup>0</sup>Q<sup>0</sup> , nous ´ecrivons

$$VQFF' = VPF' = V'Q'F' = V'P'$$

et Q¯ satisfait les conditions demand´ees, puisque sa valuation est nulle comme celle de Q<sup>0</sup> .

Enfin si F est quasi-inversible (d'o`u ωM(F) > 0) et QF = P, un d´enominateur possible est Q − P car

$$[Q-P][1-F]^{-1} = [Q-P] \sum_{n\geq 0} F^n = \sum_{n\geq 0} QF^n - P \sum_{n\geq 0} F^n$$
$$= Q + P \sum_{n\geq 1} F^{n-1} - P \sum_{n\geq 0} F^n = Q.$$

Remarquons que nous avons bien Q 6= P, sinon F = 1, ce qui est exclu, et ωM(Q − P) = 0 car ωM(Q) = 0 et ωM(P) > 0.

Exemple 80 : La s´erie rationnelle bien classique,

$$S = \sum_{w \in \mathcal{X}^*} (|w|_{x_0} - |w|_{x_1}) w,$$

avec B = 2 et donc X = {x0, x1} admet l'expression rationnelle

$$S = (x_0 + x_1)^* (x_0 - x_1)(x_0 + x_1)^*.$$

Son image par σ est l'op´erateur

$$G = [1 - (1+z)M]^{-1}[(1-z)M][1 - (1+z)M]^{-1}.$$

#### CHAPITRE 5. RECURRENCES MAHL ´ ERIENNES ´

Cherchons une ´ecriture fractionnaire de G. Nous regardons d'abord le produit F F<sup>0</sup> avec

$$F = (1-z)M, \quad F' = [1-(1+z)M]^{-1}.$$

Les op´erateurs F et F <sup>0</sup> ont des ´ecritures fractionnaires QF = P et Q0F <sup>0</sup> = P 0 en notant

$$Q = 1$$
,  $P = (1 - z)M$ ,  $Q' = 1 - (1 + z)M$ ,  $P' = 1$ .

La preuve du th´eor`eme fait calculer

$$\begin{split} \bar{Q} &= \operatorname{ppcm}(P, Q') \\ &= (1-z^2)M - (1-z^4)M^2 \\ &= [(1+z) - (1+z^2)M][(1-z)M] = [(1-z^2)M][1-(1+z)M] \end{split}$$

ce qui donne l'´egalit´e

$$[(1+z) - (1+z^2)M]FF' = (1-z^2)M.$$

Nous en tirons

$$[(1+z) - (1+z^2)M][1 - (1+z)M]G = (1-z^2)M$$

ou encore

$$[(1+z) - 2(1+z+z^2)M + (1+z^2)^2M^2]G = (1-z^2)M.$$

Exemple 81 : Dans la mˆeme veine, la s´erie

$$S = \sum_{w \in \mathcal{X}^*} |w|_{x_0} w$$

admet l'expression rationnelle

$$S = \mathcal{X}^* x_0 \mathcal{X}^*$$

et donne l'op´erateur

$$G = [1 - (1 + z + \dots + z^{B-1})M]^{-1}M[1 - (1 + z + \dots + z^{B-1})M]^{-1}.$$

En proc´edant comme ci-dessus, nous obtenons l'´egalit´e :

$$[1 - \Sigma^B M][1 - \Sigma M]G = M,$$

avec

$$\Sigma = 1 + z + \dots + z^{B-1}$$
 et  $\Sigma^B = 1 + z^B + \dots + z^{B(B-1)}$ .

Le r´esultat pr´ec´edent am`ene deux commentaires. D'abord nous pourrions esp´erer que P et Q soient B-rationnels, id est dans σKhX i, mais σKhX i n'est pas stable par ppcm et cette propri´et´e n'est pas satisfaite.

Exemple 82 : Les deux op´erateurs 2-rationnels 1 − M et 1 − zM ont pour ppcm

$$-(1+z) + (1+z+z^2)M - z^2M^2$$

et les deux premiers coefficients ne satisfont pas la contrainte sur les degr´es, donc leur ppcm n'est pas rationnel.

La consid´eration du ppcm n'est qu'un argument technique, mais reprenons une partie du calcul effectu´e dans le premier exemple. Avec

$$F = (1-z)M, \quad F' = [1-(1+z)M]^{-1},$$

nous avons vu que

$$[(1+z) - (1+z^2)M]FF' = (1-z^2)M.$$

L'ensemble des Q tels que QFF' soit dans  $\mathbb{K}[z,M]$  est un idéal à gauche de  $\mathbb{K}[z,M]$  et nous venons de trouver un élément de cet idéal principal, qui est de degré 1 en M. Si cet idéal était engendré par un élément de  $\mathbb{K}[z]$  non nul, FF' serait dans  $\mathbb{K}[z,M]$  et ce n'est pas le cas puisque

$$FF' = (1-z)M\sum_{n>0} \frac{1-z^{2^n}}{1-z}M^n = \sum_{n>0} \frac{1-z^{2^{n+1}}}{1+z}M^{n+1}$$

et qu'il y a unicité de l'écriture des opérateurs rationnels. Ainsi

$$(1+z)-(1+z^2)M$$

est un générateur de l'idéal et bien que ses coefficients soient premiers entre eux, le coefficient 1 + z ne satisfait pas la contrainte sur les degrés qui caractérise les opérateurs rationnels.

Ensuite d'après le théorème, si F est un opérateur B-rationnel à coefficients dans  $\mathbb{K}$ , nous pouvons trouver P et U dans  $\mathbb{K}(z)[M]$  tels que

$$(1-U)F = P.$$

Dans l'exemple précédent, nous avons ainsi

$$[1 - \frac{1+z^2}{1+z}M]FF' = (1-z)M.$$

Cependant F, F' et donc FF' sont dans  $\mathbb{Z}[z][[M]]$  et il est naturel de se demander s'il est possible de prendre P et U dans  $\mathbb{Z}[z][M]$ . Ce serait un analogue du théorème de Fatou pour les séries rationnelles en une indéterminée. Cela n'est pas possible puisque 1-U serait multiple de  $(1+z)-(1+z^2)M$  par un polynôme de  $\mathbb{Z}[z]$ .

L'écriture fractionnaire des opérateurs B-rationnels a pour application immédiate le lien entre séries B-régulières et équations de Mahler, dont nous obtenons ainsi une seconde démonstration.

**Théorème 21.** Une série B-régulière f, à coefficients dans un corps commutatif  $\mathbb{K}$ , vérifie une équation B-Mahler

$$Af = b$$

non triviale (id est  $A \neq 0$ ) avec un second membre, b, polynôme. Quitte à augmenter l'ordre de l'équation, on peut supposer que b = 0.

Rappelons qu'une telle équation est de la forme

$$\sum_{k=0}^{N} c_k(z) f(z^{B^k}) = b(z),$$

les coefficients  $c_k$  étant des polynômes.

DÉMONSTRATION. Cette propriété résulte simplement de l'écriture fractionnaire des opérateurs : si QF = P et f = F1, Qf = P1 avec des notations sous-entendues. En appliquant l'opérateur (cf. page 29)

$$P_{B,n} = \text{ppcm}(1 - M, z^{B-1} - M, \dots, z^{(B-1)n} - M),$$

qui annule  $1, z, \dots, z^n$ , si b est de degré n, on se ramène à une équation homogène.

#### CHAPITRE 5. RECURRENCES MAHL ´ ERIENNES ´

Exemple 83 : Consid´erons `a nouveau la suite (c(n))n≥<sup>0</sup> des entiers naturels dont l'´ecriture en base 3 ne comporte pas le chiffre 1, rang´es dans l'ordre croissant. Le langage correspondant dans X<sup>3</sup> est C d´efini par

$$\mathcal{C} = \varepsilon + \mathcal{C}\{x_0 + x_2\},\$$

ce qui se traduit par les relations de r´ecurrence

$$c(2n) = 3 c(n)$$
  
 $c(2n+1) = 3 c(n) + 2.$ 

Si

$$c(z) = \sum_{n\geq 0} c(n)z^n = 2z + 6z^2 + 8z^3 + \cdots,$$

ces relations montrent qu'une base du Z-module engendr´ee par l'orbite de c(z) sous l'action de X ∗ 2 est constitu´ee de

$$e_0(z) = c(z)$$
  
 $e_1(z) = 1/(1-z).$ 

Avec les notations d´ej`a employ´ees

$$\lambda = \begin{pmatrix} 0 & 1 \end{pmatrix} \text{ et } \gamma = \begin{pmatrix} 1 \\ 0 \end{pmatrix},$$

$$S_{0}e_{0} = 3e_{0}, \quad S_{1}e_{0} = 3e_{0} + 2e_{1}$$

$$S_{0}e_{1} = e_{1}, \quad S_{1}e_{1} = e_{1},$$

$$A_{0} = \begin{pmatrix} 3 & 0 \\ 0 & 1 \end{pmatrix}, \quad A_{1} = \begin{pmatrix} 3 & 0 \\ 2 & 1 \end{pmatrix},$$

$$\Xi = \begin{pmatrix} 3(x_{0} + x_{1}) & 0 \\ 2x_{1} & x_{0} + x_{1} \end{pmatrix} \text{ et } \Xi_{+} = \begin{pmatrix} 3x_{1} & 0 \\ 2x_{1} & x_{1} \end{pmatrix}.$$

En posant

$$U = [3(x_0 + x_1)]^*$$
  
 
$$V = [x_0 + x_1]^*$$

nous trouvons

$$\Xi^* = \begin{pmatrix} U & 0 \\ 2Vx_1U & V \end{pmatrix},$$

$$I + \Xi_+ \Xi^* = \begin{pmatrix} \varepsilon + 3x_1U & 0 \\ 2x_1U + 2x_1Vx_1U & \varepsilon + x_1V \end{pmatrix},$$

$$S = \lambda(I + \Xi_+ \Xi^*)\gamma$$

$$= 2x_1[\varepsilon + [x_0 + x_1]^*x_1][3(x_0 + x_1)]^*$$

et c(z) est l'image de 1 par l'op´erateur

$$F = 2[1 - 3(1 + z)M]^{-1}[1 + zM[1 - (1 + z)M]^{-1}]zM.$$

Comme

$$[z - (1+z^2)M][1 - 3(1+z)M]F = 2[z - M]zM,$$

c(z) v´erifie l'´equation

$$[z - (1+z^2)M][1 - 3(1+z)M]c(z) = 0.$$

L'´equation

$$[z - (1+z^2)M]f(z) = 0,$$

donne

$$f(z) = \frac{Cz}{1 - z^2}$$

et nous voyons que C = 2. Ainsi

$$[1 - 3(1 + z)M]c(z) = \frac{2z}{1 - z^2},$$

ce que nous aurions bien entendu pu ´etablir directement en utilisant les relations de r´ecurrence. En r´esolvant l'´equation nous obtenons l'expression explicite

$$c(z) = 2\sum_{n\geq 0} \frac{3^n z^{2^n}}{(1-z)(1+z^{2^n})}.$$

#### <span id="page-126-0"></span>5.3 Extension aux anneaux

Si l'anneau de r´ef´erence n'est pas int`egre, il n'y a pas de raison qu'une s´erie B-r´eguli`ere soit mahl´erienne mˆeme si l'anneau est nœth´erien. Nous allons voir qu'il y a toujours une ´equation de Mahler v´erifi´ee par la s´erie, avec toutefois le risque que cette ´equation se r´eduise `a 0 = 0. En pratique ce ne sera pourtant pas le cas.

Introduisons B N<sup>2</sup> + 2N ind´etermin´ees ar,i,j , λ<sup>j</sup> , γ<sup>i</sup> avec 0 ≤ r < B, 1 ≤ i, j ≤ N. La s´erie g´en´erique B-r´eguli`ere de rang N est `a coefficients dans Z[a, λ, γ] et d´efinie par la repr´esentation lin´eaire

$$A_r = (a_{r,i,j})_{1 \le i,j \le N},$$
  
$$\lambda = (\lambda_j)_{1 \le j \le N}, \quad \gamma = (\gamma_i)_{1 \le i \le N}.$$

L'algorithme ´equation de mahler donne son ´equation minimale,

$$c_0(z)g(z) + c_1(z)g(z^B) + \dots + c_N(z)g(z^{B^N}) = 0.$$

Le coefficient ck(z) est un polynˆome de degr´e N X−1 `=1 `B` + X k−1 `=1 B ` . De plus ck(z) est une forme N-aire en γ et une forme (k + 1)-aire par rapport `a a. Par exemple pour N = 2 et B = 2, le coefficient c<sup>0</sup> vaut

$$c_0(z) = \left[ \gamma_2^2 a_{0,1,2} + \gamma_2 \gamma_1 a_{0,1,1} - \gamma_1 \gamma_2 a_{0,2,2} - \gamma_1^2 a_{0,2,1} \right] + z^2 \left[ \gamma_2 \gamma_1 a_{1,1,1} + \gamma_2^2 a_{1,1,2} - \gamma_1^2 a_{1,2,1} - \gamma_1 \gamma_2 a_{1,2,2} \right].$$

Maintenant pour une s´erie (A, B)-r´eguli`ere donn´ee par une repr´esentation lin´eaire de dimension N, nous substituons aux ar,i,j , λ<sup>j</sup> , γ<sup>i</sup> les ´el´ements correspondants de A et nous obtenons ainsi une ´equation de Mahler. Evidemment il se pourrait bien que tous les coefficients de l'´equation soient nuls.

Appliquons ceci `a des s´eries B-automatiques. Puisque l'´equation est ind´ependante de λ, il est inutile de le pr´eciser et c'est pourquoi nous parlons de B-machines dans les exemples qui suivent. En interpr´etant 0 et 1 comme des entiers, nous obtenons une ´equation `a coefficients entiers. Seule la donn´ee du vecteur ligne λ, qui correspond `a la fonction de sortie, d´etermine l'anneau utilis´e. Celui-ci ´etant donn´e, nous avons une ´equation `a coefficients dans le sous-anneau premier Z/(κ), si l'anneau est de caract´eristique κ.

Exemple 84 : Avec la 2-machine d´efinie par

$$A_0 = \begin{pmatrix} 0 & 1 \\ 1 & 0 \end{pmatrix}, \quad A_1 = \begin{pmatrix} 0 & 1 \\ 1 & 0 \end{pmatrix}, \quad \gamma = \begin{pmatrix} 1 \\ 0 \end{pmatrix},$$

nous obtenons l'´equation

$$f(z) - (1+z^2)(1+z)f(z^4) = 0.$$

#### CHAPITRE 5. RECURRENCES MAHL ´ ERIENNES ´

Exemple 85 : La s´erie de Baum-Sweet `a coefficients dans F<sup>2</sup> est alg´ebrique de degr´e 3 et admet un d´eveloppement en fraction continu´ee dont les quotients partiels ont des degr´es born´es, ce qui est remarquable. La suite des coefficients est 2-automatique et la 2-machine de Baum-Sweet [\[3,](#page-228-7) p. 247], donn´ee par la repr´esentation lin´eaire

$$A_0 = \begin{pmatrix} 0 & 1 & 0 \\ 1 & 0 & 0 \\ 0 & 0 & 1 \end{pmatrix}, \quad A_1 = \begin{pmatrix} 1 & 0 & 0 \\ 0 & 0 & 0 \\ 0 & 1 & 1 \end{pmatrix}, \quad \gamma = \begin{pmatrix} 1 \\ 0 \\ 0 \end{pmatrix}$$

a pour ´equation minimale

$$z^{2}f(z) - (1+z^{3}+z^{4})f(z^{2}) + z^{6}f(z^{4}) + (1+z^{4})f(z^{8}) = 0.$$

Sur ces exemples l'´equation minimale de la s´erie g´en´erique ne devient triviale dans aucun anneau.

## <span id="page-128-0"></span>Chapitre 6

## Crit`eres de B-r´egularit´e

Le r´esultat le plus frappant de la th´eorie des suites automatiques est le th´eor`eme de Christol, Kamae, Mend`es France et Rauzy, qui relie deux notions a priori ´etang`eres. Rappelons en l'´enonc´e [\[3,](#page-228-7) [18\]](#page-228-10).

Th´eor`eme 22. Une s´erie formelle f(z) `a coefficients dans le corps fini F<sup>q</sup> est q-automatique si et seulement si elle est alg´ebrique sur le corps des fractions rationnelles Fq(z).

Nous avons consacr´e le chapitre pr´ec´edent `a l'extension du sens direct de ce th´eor`eme aux s´eries B-r´eguli`eres. Ce chapitre porte sur la r´eciproque.

Ce th´eor`eme a d´ej`a re¸cu de nombreuses applications [\[2,](#page-228-13) [4,](#page-228-14) [54\]](#page-230-16), aussi nous contenterons nous d'en citer une qui est peu connue.

Exemple 86 : Le n-i`eme nombre de Bell \$n, est le nombre de partitions d'un ensemble `a n ´el´ements. La s´erie g´en´eratrice exponentielle des nombres de Bell est bien connue [\[22\]](#page-229-15),

$$\widehat{\varpi}(z) = \sum_{n \ge 0} \varpi_n \, \frac{z^n}{n!} = e^{e^z - 1}.$$

La s´erie g´en´eratrice ordinaire

$$\varpi(z) = \sum_{n \ge 0} \varpi_n \, z^n = 1 + z + 2 \, z^2 + 5 \, z^3 + 15 \, z^4 + 52 \, z^5 + \cdots$$

poss`ede un d´eveloppement en fraction continu´ee de Jacobi dont l'expression est tr`es simple [\[32,](#page-229-16) chap. 5] [\[37,](#page-229-17) chap. 5],

$$\varpi(z) = \frac{1}{1 - 1.z - \frac{1.z^2}{1 - 2.z - \frac{2.z^2}{1 - 3.z - \frac{3.z^2}{}}}}$$

Cette formule s'obtient en repr´esentant une partition par un chemin valu´e obtenu par l'interm´ediaire d'un diagramme assez naturel (cf. figure [6.1\)](#page-129-0). A chaque bloc de la partition est associ´e le segment dont les extr´emit´es sont le plus petit et le plus grand ´el´ement du bloc.

Supposons que nous r´eduisions les coefficients modulo un nombre premier p ; la fraction continu´ee devient alors finie et la s´erie g´en´eratrice est rationnelle. La suite des nombres de Bell r´eduits modulo p est donc p´eriodique.

Introduisons maintenant une contrainte sur les partitions consid´er´ees. Nous demandons que deux segments associ´es `a des blocs diff´erents soient ou bien disjoints ou bien l'un dans l'autre, ce qui d´efinit la notion de

#### CHAPITRE 6. CRITÈRES DE B-RÉGULARITÉ

<span id="page-129-0"></span>Figure 6.1

Le diagramme ci-dessus est associé à la partition de [1,15] dont les blocs sont {1,3,5}, {2,7}, {4,8,9,12}, {6,11,15}, {10} et {13,14}. Chaque bloc fournit un intervalle visualisé par un segment horizontal, le plus petit intervalle qui contient le bloc.

partition non chevauchantes [35]. La série génératrice ordinaire du nombre de partitions non chevauchantes,  $\varpi_n^*$ , d'un ensemble à n éléments

$$\varpi^*(z) = \sum_{n>0} \varpi_n^* z^n = 1 + z + 2z^2 + 5z^3 + 14z^4 + 43z^5 + \cdots,$$

a pour développement en fraction continuée de Jacobi

$$\varpi^*(z) = \frac{1}{1 - 1.z - \frac{1.z^2}{1 - 2.z - \frac{1.z^2}{1 - 3.z - \frac{1.z^2}{\vdots}}}}$$

En la réduisant modulo p, nous voyons apparaître une fraction continuée périodique et  $\varpi^*(z)$  est donc un algébrique de degré 2 sur le corps  $\mathbb{F}_p(z)$ , c'est-à-dire une série p-automatique. En travaillant modulo 2, on trouve par exemple la récurrence [35, p. 431]

$$f_0 = 1$$
,  $f_{2n+1} = 1$ ,  $f_{2n+2} = 1 - f_n$ .

Le théorème de Christol, Kamae, Mendès France et Rauzy, pour plaisant qu'il soit, n'est cependant pas satisfaisant sur certains points. D'abord il impose que la caractéristique du corps des coefficients soit la base de numération, ce qui n'est guère naturel. Remarquons en passant qu'il revient au même de dire q-automatique ou p-automatique, si p est la caractéristique de  $\mathbb{F}_q$ . La suite du nombre de partitions hexaires d'un entier n'est pas 2-automatique si on la réduit modulo 2, par contre elle est alors 6-automatique. Ensuite ce procédé de réduction modulo un entier n'a pas de raison d'être limité aux modules premiers et la suite du nombre de partitions binaires d'un entier est 2-automatique quand on la réduit modulo 2, mais aussi modulo 4, 8, 16 ou 32. Enfin nous aimerions disposer d'un énoncé similaire pour des suites d'entiers ou de nombres complexes.

Comme nous l'avons vu au chapitre précédent les équations fonctionnelles qui sont naturelles dans le contexte des séries régulières sont les équations de Mahler et non les équations algébriques, comme pourrait le faire penser le théorème de Christol, Kamae, Mendès France et Rauzy. La confusion vient de ce que tout série formelle f(z) de  $\mathbb{F}_q[[z]]$  vérifie  $f(z^q) = f(z)^q$ . Nous cherchons donc un critère, une condition suffisante, pour qu'une série formelle solution d'une équation de Mahler

$$c_0(z) f(z) + c_1(z) f(z^B) + \dots + c_N(z) f(z^{B^N}) = b(z)$$

soit B-r´eguli`ere.

Commen¸cons par un crit`ere ´evident et simple, qui est relativement `a part et que nous ne citons que pour m´emoire.

Th´eor`eme 23. Si une s´erie formelle `a coefficients dans un anneau commutatif, f ∈ A[[z]] est solution d'une ´equation B-Mahler

$$[1 - A]f = b$$

avec A ∈ A[z, M] quasi-inversible B-rationnel et b(z) ∈ A[[z]] B-r´eguli`ere, alors f(z) est Br´eguli`ere.

Demonstration ´ . En effet A est quasi-inversible et comme il est B-rationnel son quasi-inverse (1 − A) −1 l'est aussi. Il en r´esulte que f = (1 − A) −1 b est B-r´eguli`ere.

Tous les autres crit`eres que nous donnons portent sur le coefficient c0(z), que nous pouvons supposer non nul d'apr`es un r´esultat du chapitre 3. Nous commen¸cons par d´evelopper un crit`ere pour le cas o`u c0(z) vaut essentiellement 1. Il est facile mais important car il couvre beaucoup d'exemples. Nous l'´etendons ensuite en un crit`ere g´en´eral, dont les suivants ne sont que des cas particuliers. Nous montrons ainsi qu'une s´erie formelle `a coefficients dans un corps fini et v´erifiant une ´equation B-Mahler est B-r´eguli`ere quand la caract´eristique du corps divise B. Cet ´enonc´e est une g´en´eralisation directe du th´eor`eme de Christol, Kamae, Mend`es France et Rauzy, dans lequel B est exactement la caract´eristique du corps. Nous donnons ensuite un autre crit`ere, plus technique, pour le cas o`u la caract´eristique ne divise pas B et nous ´etendons ces r´esultats aux anneaux de caract´eristique non nulle. Enfin nous ´etablissons un crit`ere pour les s´eries `a coefficients dans un corps alg´ebriquement clos, ce qui nous permet par exemple de consid´erer des suites d'entiers. On peut trouver dans [\[10\]](#page-228-15) des cas particuliers de nos r´esultats.

Les conditions que nous donnons sur le coefficient c0(z) sont suffisantes pour obtenir une s´erie B-r´eguli`ere, mais il n'y a pas de raison qu'elles soient n´ecessaires. Cependant elles n'en sont pas loin comme le montre un exemple simple.

#### <span id="page-130-0"></span>6.1 Crit`ere facile

Donnons d'abord un ´enonc´e qui montrera bien le but que nous poursuivons.

Th´eor`eme 24. Si f(z) est un s´erie formelle `a coefficients dans un anneau commutatif nœth´erien A, v´erifiant une ´equation B-Mahler de la forme

$$z^{\gamma} f(z) + \sum_{k=1}^{N} c_k(z) f(z^{B^k}) = b(z),$$

o`u b(z) est une s´erie B-r´eguli`ere, alors f(z) est B-r´eguli`ere.

Exemple 87 : Si (c(n))n≥<sup>0</sup> est la suite strictement croissante des entiers naturels dont l'´ecriture en base 3 ne comporte pas le chiffre 1 et

$$c(z) = \sum_{n \ge 0} c(n)z^n = 2z + 6z^2 + 8z^3 + 18z^4 + \dots = \frac{2}{1 - z} \sum_{k \ge 0} \frac{3^k z^{2^k}}{1 + z^{2^k}},$$

la s´erie c(z) v´erifie

$$zc(z) - (1+3z+4z^2)c(z^2) + 3(1+z^2)^2c(z^4) = 0$$

donc est 2-r´eguli`ere, ce que nous savions par ailleurs [\[6\]](#page-228-9).

#### CHAPITRE 6. CRITÈRES DE B-RÉGULARITÉ

Ce résultat est facilement généralisable à des vecteurs de séries formelles,

$$F(z) = \left(\begin{array}{c} f_1(z) \\ \vdots \\ f_d(z) \end{array}\right).$$

Pour cela il faut d'abord définir ce qu'est un vecteur de séries formelles B-régulier. Il suffit d'étendre les opérateurs de section composante par composante et de calquer les définitions du cas unidimensionnel, en demandant que les sections engendrent un sous-module de  $\mathbb{A}[[z]]^d$  de type fini. Remarquons que les formules sur les opérateurs de section se généralisent sans problème, comme on le voit en explicitant les produits matriciels. En particulier si A(z) est une matrice carrée de séries formelles et F(z) un vecteur de séries formelles nous avons

$$S_r [A(z)F(z^B)] = (S_r A)(z)F(z).$$

Ensuite la notion de vecteur mahlérien apparaît d'elle-même; un vecteur de séries formelles est B-mahlérien s'il satisfait une équation de Mahler

$$C_0(z)F(z) + C_1(z)F(z^B) + \dots + C_N(z)F(z^{B^N}) = 0$$

à coefficients des matrices carrées de fractions rationnelles non toutes nulles. Nous arrivons ainsi à un énoncé qui généralise directement le précédent.

**Théorème 25.** Si l'anneau  $\mathbb{A}$  est næthérien et si  $F(z) \in \mathbb{A}[[z]]^d$  est un vecteur de séries formelles vérifiant une équation B-Mahler de la forme

$$z^{\gamma}F(z) + \sum_{k=1}^{N} C_k(z)F(z^{B^k}) = E(z)$$

dans laquelle les coefficients des matrices  $C_1(z), \ldots, C_N(z)$  sont des polynômes et E(z) est un vecteur de séries formelles B-régulier, alors le vecteur F(z) et en particulier ses composantes sont B-réguliers.

DÉMONSTRATION. Notons D le maximum des degrés des coefficients des matrices  $C_1(z), \ldots, C_N(z)$ , puis  $\mathcal{C}$  le  $\mathbb{A}$ -module engendré par les  $z^{\ell}$  pour  $\ell = -\gamma \ldots \max(1, D - \gamma)$ . Ensuite soit  $\mathcal{H}$  le module stable engendré par E(z) et enfin  $\mathcal{G}$  le module somme des  $z^{\ell}\mathcal{H}$  pour  $\ell$  entre  $-\gamma$  et  $\max(1, D - \gamma)$ . Le point élémentaire mais crucial est que

$$S_r z^{\ell} \mathcal{C} \subset \mathcal{C}, \quad S_r z^{\ell} \mathcal{G} \subset \mathcal{G} \quad \text{pour } \ell = -\gamma, \dots, \max(0, D - \gamma).$$

Pour ce qui est de C, nous pourrions aussi écrire

$$S_r\mathcal{CC}\subset\mathcal{C}$$
.

Les deux types d'inclusion se traitent de la même façon. Prenons le second qui est plus compliqué. Il suffit de considérer les  $S_r z^\ell z^{\ell'} h$  avec  $h \in \mathcal{H}, -\gamma \leq \ell, \ell' \leq \max(1, D - \gamma)$ , et donc les  $S_r z^m h$  avec  $m \in [-2\gamma, 2 \max(1, D - \gamma)]$ . Or

$$S_r z^m h = \sum_{s+t=r \bmod B} z^{(s+t) \div B} S_s(z^m) S_t h$$

(rappelons que  $u \div B$  est le quotient entier de u par B) et cette somme se réduit au terme d'indice s tel que  $s \equiv m \mod B$ . Ainsi

$$S_r z^m h = z^{m'} S_t h$$

avec  $m' = \epsilon + \lfloor m/B \rfloor$  et  $\epsilon = 0$  ou 1. Nous en tirons

$$-\gamma \le -\frac{2\gamma}{B} \le m' \le \epsilon + \left| \frac{2 \max(1, D - \gamma)}{B} \right| \le \max(1, D - \gamma).$$

La dernière inégalité pose un léger problème. Si  $B \ge 3$ , nous avons  $1 + \lfloor 2x/B \rfloor \le x$  si  $x \ge 1$  et le seul cas à considérer est celui où B = 2,  $\epsilon = 1$  et  $m \ge 1$ . Nous avons alors s = t = 1 et r = 0, ce qui implique que m est impair et donc inférieur à  $2 \max(1, D - \gamma) - 1$ . Mais dans ce cas

$$S_0 z^m h = z S_1 z^m S_1 h = z^{(m+1)/2} S_1 h$$

et

$$m' = \frac{m+1}{2} \le \frac{2 \, \max(1, D-\gamma) - 1 + 1}{2} = \max(1, D-\gamma).$$

La propriété de stabilité est donc acquise.

Ce point étant établi, nous allons montrer que le module de type fini,  $\mathcal{M}$ , constitué des

$$V = W + \sum_{k=0}^{N} A_k M^k F,$$

où W est un vecteur de  $\mathcal{G}$  et les  $A_k$  sont des matrices carrées à coefficients dans  $\mathcal{C}$ , est stable par section. Comme

$$F = z^{-\gamma}E - \sum_{k=1}^{N} z^{-\gamma}C_k M^k F$$

est dans  $\mathcal{M}$  et  $\mathbb{A}$  est nœthérien, il en résultera bien que le vecteur F est B-régulier. La section  $S_rV$  d'un vecteur V de la forme ci-dessus s'écrit

$$S_rW + S_rA_0 \left[ z^{-\gamma}E - \sum_{k=1}^N z^{-\gamma}C_kM^kF \right] + \sum_{k=1}^N [S_rA_k]M^{k-1}F$$

c'est-à-dire

$$S_rW + S_rz^{-\gamma}A_0E - \sum_{k=1}^N S_r[z^{-\gamma}A_0C_k]M^{k-1}F + \sum_{k=1}^N [S_rA_k]M^{k-1}F.$$

Le terme  $S_rW$  est dans  $\mathcal{G}$  car le module  $\mathcal{G}$  est stable par section. Le terme  $z^{-\gamma}E$  est dans  $\mathcal{G}$  et les coefficients de  $A_0$  sont dans  $\mathcal{C}$  donc des combinaisons linéaires des  $z^\ell$  avec  $\ell$  entre  $-\gamma$  et  $\max(0, D - \gamma)$ ; ainsi  $S_r z^{-\gamma} A_0 E$  est dans  $\mathcal{G}$ . Ensuite les coefficients de  $z^{-\gamma}C_k$  et de  $A_0$  sont dans  $\mathcal{C}$  donc  $S_r[z^{-\gamma}A_0C_k]$  est dans  $\mathcal{C}$ . Enfin  $S_r A_k$  est dans  $\mathcal{C}$ , comme on le voit en prenant  $\ell = 0$  dans la petite formule qui nous sert de fondement. Nous constatons bien que  $S_r V$  est dans  $\mathcal{M}$  pour tout V dans  $\mathcal{M}$ .

Ce résultat s'applique essentiellement à des suites définies par récurrence suivant le résidu modulo une puissance de B. Donnons un exemple pour bien montrer au lecteur de quoi il s'agit.

EXEMPLE 88 : Supowit et Reingold [67] ont rencontré, dans l'étude de l'appariement euclidien ("matching"), la récurrence

$$\begin{cases}
C_{4n} &= a(C_{2n+1} + C_{2n-1}) + b \\
C_{4n+1} &= a(C_{2n+1} + C_{2n}) \\
C_{4n+2} &= a(C_{2n+1} + C_{2n+1}) + b \\
C_{4n+3} &= a(C_{2n+2} + C_{2n+1})
\end{cases}$$

dans laquelle  $a=1/\sqrt{2}$  et  $b=\sqrt{3}$ , avec les conditions initiales  $C_0=C_1=0, C_2=b$  et  $C_3=ab$ . Clairement b n'est qu'un facteur d'échelle et nous pouvons le prendre égal à 1.

#### CHAPITRE 6. CRITERES DE ` B-REGULARIT ´ E´

Notons f(z) la s´erie g´en´eratrice de la suite (Cn) et fw(z) la section S2,wf(z). La r´ecurrence fournit le syst`eme

$$\begin{cases} f_{00}(z) &= a(1+z)f_1(z^2) + 1/(1-z) \\ f_{01}(z) &= af_1(z^2) + af_0(z^2) \\ f_{10}(z) &= 2af_1(z^2) + 1/(1-z) \\ f_{11}(z) &= af_0(z^2)/z + af_1(z^2) \end{cases}$$

et si nous exprimons f0(z) et f1(z) en fonction des fw(z) (w = 00, . . . , 11) nous obtenons un syst`eme d'inconnue

$$F(z) = \begin{pmatrix} f_{00}(z) \\ f_{01}(z) \\ f_{10}(z) \\ f_{11}(z) \end{pmatrix}$$

qui s'´ecrit

$$z F(z) = a C_1(z)F(z^2) + E(z)$$

en posant

$$C_1(z) = \begin{pmatrix} 0 & z(1+z) & 0 & z^2(1+z) \\ z & z & z^2 & z^2 \\ 0 & 2z & 0 & 2z^2 \\ 1 & z & z & z^2 \end{pmatrix}, \quad E(z) = \begin{pmatrix} z/(1-z) \\ 0 \\ z/(1-z) \\ 0 \end{pmatrix}.$$

Le vecteur E(z) est B-r´egulier et le th´eor`eme permet de dire qu'il en est de mˆeme de F(z). Il en est donc de mˆeme pour chacune de ses composantes et aussi de f(z).

Le r´esultat obtenu est important car il couvre quasiment tous les exemples de r´ecurrence diviser pour r´egner. Nous donnons donc l'´enonc´e ´equivalent pour les suites.

Proposition 48. Soit (un) une suite `a valeurs dans un anneau nœth´erien. Si cette suite est d´efinie par un syst`eme de relations de r´ecurrence de la forme

$$u_{B^K n + \ell} = \sum_{0 \le k < K} \sum_{j = -J}^{J} a_{\ell,k,j} u_{B^k n + j} + v_{\ell,n}$$

pour n assez grand, dans lequel K et J sont fix´es, ` parcourt les entiers de 0 `a B<sup>K</sup> − 1, les suites (v`,n)<sup>n</sup> sont B-r´eguli`eres et les a`,k,j sont dans l'anneau de r´ef´erence, alors elle est B-r´eguli`ere.

#### <span id="page-133-0"></span>6.2 Crit`ere g´en´eral

Nous ´etudions maintenant des ´equations

$$c_0(z)f(z) + c_1(z)f(z^B) + \dots + c_N(z)f(z^{B^N}) = b(z)$$

dans lesquelles le coefficient c0(z), toujours non nul, peut avoir des racines autres que 0.

Nous pourrions comme dans le paragraphe pr´ec´edent consid´erer des ´equations vectorielles

$$C_0(z) F(z) + C_1(z) F(z^B) + \dots + C_N(z) F(z^{B^N}) = E(z).$$

En pr´emultipliant les deux termes de l'´equation par la comatrice de C0(z), nous obtenons une ´equation de la forme

$$\Delta(z) F(z) + C'_1(z)F(z^B) + \dots + C'_N(z)F(z^{B^N}) = E'(z),$$

où  $\Delta(z)$  est le déterminant de  $C_0(z)$ . Une adaptation facile des conditions imposée à  $c_0(z)$  dans nos critères donne des conditions portant sur  $\Delta(z)$  pour que F(z) soit un vecteur B-régulier. Cependant il pourrait se faire que  $\Delta(z)$  soit nul même si la matrice  $C_0(z)$  n'est pas nulle. De plus nous ne connaissons pas d'exemple naturel de cette situation. Nous préférons donc nous limiter aux équations scalaires pour simplifier les écritures.

Nous voulons obtenir l'énoncé suivant.

**Théorème 26.** Soit  $\mathbb{A}$  un anneau commutatif næthérien et f(z) une série formelle à coefficients dans  $\mathbb{A}$ , qui vérifie une équation de Mahler linéaire

$$c_0(z)f(z) + c_1(z)f(z^B) + \dots + c_N(z)f(z^{B^N}) = b(z)$$

avec un second membre b(z), qui est une série B-régulière.

Nous supposons que

1. le coefficient de plus bas degré de  $c_0$  est inversible dans  $\mathbb{A}$ , id est

$$c_0(z) = Cz^{\gamma}g(z)$$

avec C inversible,  $\gamma \geq 0$  et g(0) = 1,

2. l'ensemble des

$$S_{r_K} \cdots S_{r_1} \left( \frac{1}{g(z^{B^{K-1}}) \cdots g(z^B)g(z)} \right) = S_{r_K} \frac{1}{g} \left( S_{r_{K-1}} \frac{1}{g} \left( \cdots S_{r_1} \frac{1}{g} \right) \right),$$

avec  $K \ge 0$  et  $0 \le r_k < B$  pour  $k = 1, \dots, K$ , est contenu dans un module de type fini. Alors f(z) est  $(\mathbb{A}, B)$ -régulière.

L'idée sous-jacente est fort simple. Nous posons

$$f(z) = \frac{h(z)}{\prod_{k>0} g(z^{B^k})}$$

et nous reportons cette expression dans l'équation. Ceci fournit une équation dont h(z) est solution,

$$C z^{\gamma} h(z) + c_1(z) h(z^B) + c_2(z) g(z) h(z^{B^2}) + \dots + c_N(z) \prod_{1 \le k \le N} g(z^{B^k}) h(z^{B^N}) = b(z) \prod_{k \ge 1} g(z^{B^k}),$$

à laquelle s'applique le critère facile. En effet C est inversible et le second membre est B-régulier comme produit de deux séries B-régulières (le produit infini est B-régulier car on peut lui appliquer le critère facile). Ainsi h(z) est une série B-régulière et il suffit que le produit infini

$$G(z) = \frac{1}{\prod_{k>0} g(z^{B^k})}$$

soit B-régulier pour que la série f(z) soit B-régulière.

<span id="page-134-0"></span>Or l'étude de la B-régularité d'un produit infini repose sur le lemme suivant, qui fournit la clé du théorème.

**Lemme 8.** Le produit infini  $G(z) = \frac{1}{\prod_{k \geq 0} g(z^{B^k})}$  est B-régulier si et seulement si l'ensemble des fractions rationnelles

$$S_{r_K} \cdots S_{r_1} \left( \frac{1}{g(z^{B^{K-1}}) \cdots g(z^B)g(z)} \right) = S_{r_K} \frac{1}{g} \left( S_{r_{K-1}} \frac{1}{g} \left( \cdots S_{r_1} \frac{1}{g} \right) \right),$$

avec  $K \ge 0$  et  $0 \le r_k < B$  pour  $k = 1, \dots, K$ , engendre un module de type fini.

DÉMONSTRATION. L'égalité

$$S_{r_K} \cdots S_{r_1} G(z) = \left[ S_{r_K} \cdots S_{r_1} \left( \frac{1}{g(z)g(z^B) \cdots g(z^{B^{K-1}})} \right) \right] G(z)$$

montre que la division par G(z) fait passer du module stable par section engendré par G(z) au module engendré par les fractions ci-dessus, d'où l'équivalence.

Ce lemme a aussi le mérite de montrer que l'on ne peut pas espérer obtenir un meilleur critère dans la mesure où l'on ne considère que le coefficient  $c_0(z)$ . En effet dès que  $c_0(z)$  ne satisfait pas le point 2. du théorème, le produit infini G(z) n'est pas B-régulier alors qu'il vérifie l'équation

$$c_0(z) G(z) = C z^{\gamma} G(z^B).$$

#### <span id="page-135-0"></span>6.3 Caractéristique non nulle

Pour utiliser le critère dans un anneau fini, nous allons chercher des conditions pour que les

$$S_{r_K} \frac{1}{q} S_{r_{K-1}} \frac{1}{q} \cdots S_{r_1} \frac{1}{q}$$

admettent tous une même période pour la suite de leurs coefficients. Rappelons que la période d'une fraction rationnelle a/b, où b(0) = 1, est la période des coefficients de son développement en série formelle. Nous avons étudié cette notion au chapitre 1 et nous utilisons les résultats qui y sont établis.

**Définition 42.** Si a est un entier plus grand que 2 et  $\ell$  un entier plus grand que 1,  $\lambda_a^-(\ell)$  est l'exposant de la première puissance de a qui surpasse  $\ell$ , c'est-à-dire  $\lceil \ln \ell / \ln a \rceil$ .

Cette notation est à rapprocher de la notation  $\lambda_a(\ell)$ , déjà introduite (cf. page 70). Nous avons  $\lambda_a^-(\ell) = \lambda_a(\ell)$  sauf si  $\ell$  est une puissance de a, auquel cas  $\lambda_a^-(\ell) = \lambda_a(\ell) - 1$ .

<span id="page-135-1"></span>**Proposition 49.** Soit d'une part  $B = p^{\alpha}b$  un entier naturel supérieur ou égal à 2, avec b non divisible par p, et d'autre part g(z) un polynôme sur le corps  $\mathbb{F}_q$  de caractéristique p, avec  $g(0) \neq 0$ , dont la période est T et qui se décompose en

$$\prod_{i} g_i^{m_i}$$

et enfin

$$\mu = \max_{i} m_i.$$

La période de

$$g(z)g(z^{B})g(z^{B^{2}})\cdots g(z^{B^{K-1}})$$

vant

$$TB^{K-1}p^{\epsilon} \quad avec \; \left\{ \begin{array}{ccc} -1 \leq \epsilon \leq \alpha & si \; \alpha > 0, \\ 1 - \lambda_p^-(\mu) \leq \epsilon \leq \lambda_p^-(K) & si \; p \; ne \; divise \; pas \; B \; (\alpha = 0). \end{array} \right.$$

De plus le minorant est atteint dans ces inégalités si b a des facteurs communs avec chacune des périodes des facteurs  $g_i$ .

DÉMONSTRATION. Commençons d'abord par supposer que  $g = h^m$ , avec h irréductible, ce qui fait que

$$g(z)g(z^B)g(z^{B^2})\cdots g(z^{B^{K-1}}) = h(z)^m h(z^b)^{p^{\alpha}m} h(z^{b^2})^{p^{2\alpha}m} \cdots h(z^{b^{K-1}})^{p^{(K-1)\alpha}m}.$$

Le ppcm des périodes des facteurs irréductibles est  $b^{(K-1)}t$ , si t est la période de h, car la substitution de  $z^b$  à z fait apparaître des facteurs de période bt dans tous les cas et de période t à l'occasion. Quant à l'ordre de multiplicité de chaque facteur il est égal à m,  $p^{\alpha}m$ ,  $\cdots$  ou  $p^{(K-1)\alpha}m$ , suivant le facteur h(z),  $h(z^b)$ ,  $\cdots$  dans lequel il figure, sauf peut-être pour les facteurs irréductibles dont la période est première avec b, car il peuvent apparaître dans plusieurs facteurs  $h(z^{b^{\ell}})$ . Dans ce cas, le maximum possible est

$$m + p^{\alpha}m + \dots + p^{(K-1)\alpha}m = \begin{cases} m \frac{p^{K\alpha} - 1}{p^{\alpha} - 1} & \text{si } \alpha \neq 0, \\ mK & \text{si } \alpha = 0. \end{cases}$$

Par contre si b et t ne sont pas premiers entre eux tous les  $h(z^{b^{\ell}})$  ont des facteurs premiers distincts et les multiplicités sont bien les m,  $p^{\alpha}m$ ,  $\cdots$  ou  $p^{(K-1)\alpha}m$ .

Ainsi la période de  $g(z)g(z^B)g(z^{B^2})\cdots g(z^{B^{K-1}})$  vaut  $b^{K-1}tp^{\ell}$ , avec

$$\lambda_p^-(mp^{(K-1)\alpha}) \le \ell \le \lambda_p^-\left(m\frac{p^{K\alpha}-1}{p^{\alpha}-1}\right)$$
 si  $p$  divise  $B$ ,

et

$$1 \le \ell \le \lambda_p^-(mK)$$
 si  $p$  ne divise pas  $B$ ,

puisque il faut prendre pour  $\ell$  la première puissance de p supérieure à toutes les multiplicités des facteurs irréductibles. De plus la borne gauche est atteinte quand au moins un diviseur premier de b est un diviseur de T car les facteurs irréductibles sont alors tous distincts, d'après le corollaire de la proposition 6 page 20.

Passons ensuite au cas général. Si  $g = \prod g_i^{m_i}$  avec des  $g_i$  irréductibles, la période de g(z) est  $T = \tau p^{\lambda_p^-(\mu)}$ ,

en notant  $\tau$  le ppcm des périodes des  $g_i^{i}$  et  $\mu$  le plus grand des  $m_i$ . D'autre part le ppcm des résultats précédents fournit la période de  $g(z)g(z^B)g(z^{B^2})\cdots g(z^{B^{K-1}})$ .

Premièrement, dans le cas où p divise B, nous obtenons  $\tau b^{K-1}p^{\lambda}$ , avec

$$\lambda_p^-(\mu p^{(K-1)\alpha}) \le \lambda \le \lambda_p^-(\mu \frac{p^{K\alpha} - 1}{p^{\alpha} - 1}),$$

ou l'inégalité plus large

$$\log_p \mu + (K-1)\alpha \le \lambda \le \log_p \mu + K\alpha$$

et la période s'écrit

$$\tau b^{K-1} p^{\lambda} = \tau p^{\lambda_p^-(\mu)} b^{K-1} p^{(K-1)\alpha} p^{\lambda - \lambda_p^-(\mu) - (K-1)\alpha} = T B^{K-1} p^{\epsilon}$$

avec

$$-1 < \epsilon \le \alpha$$
.

Deuxièmement, si p ne divise pas B, la période est  $\tau b^{K-1} p^{\lambda}$ , avec

$$1 \le \lambda \le \lambda_n^-(\mu K)$$
.

Dans ce cas la p´eriode vaut

$$\tau b^{K-1} p^{\lambda} = \tau b^{K-1} p^{\lambda_p^-(\mu)} p^{\lambda - \lambda_p^-(\mu)} = T B^{K-1} p^{\epsilon}$$

avec

$$1 - \lambda_p^-(\mu) \le \epsilon \le \lambda_p^-(K).$$

Enfin on peut garantir que la borne gauche est atteinte dans les encadrements si c'est le cas pour chacun des facteurs g<sup>i</sup> de g et il suffit pour cela que b ait un facteur commun avec chacune des p´eriodes de ces facteurs irr´eductibles.

#### <span id="page-137-0"></span>6.3.1 Premier crit`ere pour les corps finis

Nous ´etendons d'abord le crit`ere donn´e par le th´eor`eme de Christol, Kamae, Mend`es France et Rauzy, dans lequel la caract´eristique p est exactement la base de num´eration B.

Th´eor`eme 27. Si f(z) est une s´erie formelle `a coefficients dans le corps Fq, de caract´eristique p, v´erifiant une ´equation de Mahler lin´eaire (non triviale),

$$\sum_{k=0}^{N} c_k(z) f(z^{B^k}) = b(z),$$

avec un second membre B-r´egulier et si p divise B alors f(z) est B-r´eguli`ere.

Demonstration ´ . Comme nous l'avons d´ej`a dit, nous pouvons supposer c<sup>0</sup> 6= 0, ce qui permet d'utiliser le crit`ere g´en´eral. Les g(z BK−<sup>1</sup> )· · · g(z <sup>B</sup>)g(z) admettent tous comme p´eriode T BK−1p , o`u est d´efini comme dans la proposition [49.](#page-135-1) Si p divise B, nous avons 0 ≤ ≤ α, en notant α la valuation p-adique de B. Comme l'application d'un op´erateur de B-section divise la p´eriode par B (plus pr´ecis´ement la p´eriode passe de τ `a τ /pgcd(τ, B)) les

$$S_{r_K} \cdots S_{r_1} \left( \frac{1}{g(z^{B^{K-1}}) \cdots g(z^B)g(z)} \right)$$

ont une p´eriode qui divise T p et donc T pα. Ils sont donc tous dans un espace vectoriel de dimension finie. La B-r´egularit´e en d´ecoule.

#### <span id="page-137-1"></span>6.3.2 Deuxi`eme crit`ere pour les corps finis

Si p ne divise pas B, la d´emonstration ne fonctionne plus parce que le de la proposition [49](#page-135-1) peut atteindre la valeur λp(K), qui n'est pas born´ee. Cependant ceci n'est qu'une majoration et si tous les facteurs irr´eductibles des

$$g(z^{B^{K-1}})\cdots g(z^{B^2})g(z)$$

sont distincts, la conclusion subsiste. C'est le cas si la partie de B ´etrang`ere `a p a des diviseurs communs avec chacune des p´eriodes des facteurs irr´eductibles de g(z).

Th´eor`eme 28. Soit f(z) une s´erie formelle `a coefficients dans F<sup>q</sup> et v´erifiant une ´equation B-Mahler

$$c_0(z)f(z) + c_1(z)f(z^B) + \dots + c_N(z)f(z^{B^N}) = b(z).$$

dans laquelle

$$c_0(z) = Cz^{\gamma}g(z)$$

avec C inversible, γ ≥ 0, g(0) = 1 et b(z) une s´erie B-r´eguli`ere.

Si B et chacune des p´eriodes des facteurs irr´eductibles de g admettent un diviseur premier commun, autre que la caract´eristique p, alors f(z) est B-r´eguli`ere.

Demonstration ´ . Le dernier point de la proposition [49](#page-135-1) montre que a la valeur minimale 1 − λ − p (µ) et, comme dans le premier crit`ere, les

$$S_{r_K} \cdots S_{r_1} \left( \frac{1}{g(z^{B^{K-1}}) \cdots g(z^B)g(z)} \right)$$

ont une p´eriode qui divise T p1−<sup>λ</sup> p (µ) et sont donc dans un espace de dimension finie.

Exemple 89 : Le polynˆome g(z) = 1 + z <sup>2</sup> + z <sup>3</sup> de F2[z] admet la p´eriode 7. Une s´erie formelle de F4[[z]], qui v´erifie une ´equation de la forme

$$z^{\gamma}(1+z^2+z^3)f(z)+c_1(z)f(z^{21})+c_2(z)f(z^{441})=b(z),$$

est donc 21-r´eguli`ere. (Ici p = 2, q = 4, B = 21 et T = 7.)

Nous avons obtenu le meileur r´esultat possible dans la mesure o`u nous ne consid´erons que le coefficient c0(z) dans l'´equation de Mahler, comme le montre l'´enonc´e suivant.

<span id="page-138-0"></span>Proposition 50. Si la caract´eristique du corps F<sup>q</sup> ne divise pas B, si la partie de B ´etrang`ere `a p est premi`ere avec l'une des p´eriodes des facteurs irr´eductibles de g(z), alors la s´erie

$$f(z) = \prod_{k \geq 0} \frac{1}{g(z^{B^k})} \in \mathbb{F}_q[[z]]$$

n'est pas (Fq, B)-r´eguli`ere.

Commen¸cons par un exemple.

Exemple 90 : Il est bien connu de l'honorable lecteur, qui a eu la patience de nous suivre jusqu'ici, que le polynˆome irr´eductible

$$g(z) = 1 + z^2 + z^3 \in \mathbb{F}_2[z],$$

admet la p´eriode T = 7. Si nous prenons B = 3, la congruence

$$B^2 = 9 \equiv 2 \bmod 7,$$

montre que g(z) est facteur de g(z 9 ) d'apr`es le corollaire [3](#page-23-0) de la page . Il est donc aussi facteur de g(z <sup>81</sup>), . . . , g(z 9 ` ), . . . et le polynˆome

$$g(z^{3^{K-1}})\cdots g(z^3)g(z)$$

a donc pour p´eriode

$$7.3^{K-1}.2^{\epsilon}$$

avec

$$\epsilon \ge \lambda_2(\lfloor (K+3)/2 \rfloor) > -1 + \log_2 K.$$

En effet d'une part g(z 3 k ) a pour p´eriode T.3 k et le ppcm des p´eriodes est 7.3 K−1 , d'autre part g(z) apparaˆıt dans un terme sur deux et donc avec une multiplicit´e en K/2, pr´ecis´ement 1 + b(K − 1)/2c.

Les s´eries

$$S_{r_K}\cdots S_{r_1}\left(\frac{1}{g(z^{3^{K-1}})\cdots g(z^9)g(z)}\right)$$

ont donc une p´eriode de l'ordre de K et comme ceci n'est pas born´e, elles ne sont pas dans un sous-espace vectoriel de dimension finie de F2[[z]]. D'apr`es le lemme [8](#page-134-0) page , la s´erie

$$f(z) = \prod_{k \ge 0} \frac{1}{1 + z^{2 \cdot 3^k} + z^{3 \cdot 3^k}} \in \mathbb{F}_2[[z]]$$

n'est pas (F2,3)-r´eguli`ere.

Passons au cas g´en´eral.

Demonstration ´ . Comme pour l'exemple pr´ec´edent, il suffit de montrer que les

$$S_{r_K} \cdots S_{r_1} \left( \frac{1}{g(z^{B^{K-1}}) \cdots g(z^B)g(z)} \right)$$

ont des p´eriodes non born´ees. On peut supposer que g(z) est un polynˆome irr´eductible car la pr´esence de facteurs distincts ou multiples ne fait qu'accroˆıtre les p´eriodes. D'apr`es le corollaire [3](#page-23-0) page , le polynˆome g(z) est facteur de g(z B<sup>k</sup> ) si et seulement si B<sup>k</sup> est congru `a une puissance de q modulo T. Cependant p ne divise pas T (on peut montrer que T divise q <sup>d</sup> − 1 si d est le degr´e de g(z)), et il suffit de prendre 1 comme puissance de q modulo T pour conclure que g(z) est facteur de tous les g(z B<sup>k</sup> ) tels que k soit multiple de l'ordre de B modulo T. Ainsi les s´eries

$$S_{r_K} \cdots S_{r_1} \left( \frac{1}{g(z^{B^{K-1}}) \cdots g(z^B)g(z)} \right)$$

ont une p´eriode de l'ordre de K et le r´esultat en d´ecoule.

#### <span id="page-139-0"></span>6.3.3 Crit`ere pour les quotients Z/(p a )

Pour ´etablir des propri´et´es de B-r´egularit´e si l'anneau est un quotient Z/(p a ) avec p premier, nous utilisons encore des propri´et´es de p´eriodicit´e. Comme nous avons d´ej`a ´etudi´e le cas du corps Fp, elles vont r´esulter du lemme suivant.

Lemme 9. Soit p un nombre premier et g ∈ Z/(p <sup>a</sup>+1)[z] avec g(0) 6∈ (p a ). Si g admet la p´eriode t dans Z/(p a ), alors g admet la p´eriode pt dans Z/(p <sup>a</sup>+1).

Demonstration ´ . Si g admet la p´eriode t dans Z/(p a ), il divise z <sup>t</sup> − 1 id est

$$z^t = 1 + g(z)h(z) + p^a m(z),$$

avec h, m ∈ Z/(p <sup>a</sup>+1)[z], et, en ´elevant `a la puissance p, cela donne

$$z^{pt} = 1 + g(z)H(z) + p^{a+1}M(z) = 1 + g(z)H(z),$$

ce qui montre que pt est une p´eriode de g.

D´efinition 43. Soit g ∈ Z/(m), avec g(0) inversible ; si p est un diviseur premier de m, nous notons T(g, p) la p´eriode de g dans Z/(p).

Proposition 51. Soit p un nombre premier et f une s´erie formelle sur Z/(p a ), qui v´erifie une ´equation B-Mahler

$$c_0(z)f(z) + c_1(z)f(z^B) + \dots + c_N(z)f(z^{B^N}) = b(z).$$

avec un second membre B-r´egulier.

Nous supposons que

1. le coefficient de plus bas degr´e de c<sup>0</sup> est inversible dans Z/(p a ), id est

$$c_0(z) = Cz^{\gamma}g(z)$$

avec C inversible, γ ≥ 0 et g(0) = 1 ;

2. l'une des deux conditions suivantes est v´erifi´ee :

- $-p \mid B$ ,
- pour chaque facteur irréductible  $g_i$  de g, il existe un nombre premier p', différent de p, tel que  $p' \mid B$  et  $p' \mid T(g_i, p)$ .

Alors f est  $(\mathbb{Z}/(p^a), B)$ -réqulière.

DÉMONSTRATION. D'après les conditions imposées, le polynôme  $g(z^{B^{K-1}})\cdots g(z^B)g(z)$  admet, dans  $\mathbb{Z}/(p)$  la période  $T(g,p)B^{K-1}p^{\epsilon}$  avec  $\epsilon$  indépendant de K. D'après le lemme, ce polynôme admet dans  $\mathbb{Z}/(p^a)$  la période  $T(g,p)B^{K-1}p^{\epsilon+a}$ . Il en résulte que les

$$S_{r_K}\cdots S_{r_1}\left(\frac{1}{g(z^{B^{K-1}})\cdots g(z^B)g(z)}\right),$$

avec  $K \ge 1$ ,  $0 \le r_k < B$  pour  $k = 1, \dots, K$ , sont toutes des séries périodiques admettant la période  $T(g, p)p^{\epsilon+a}$ . Elles forment donc un ensemble fini et la B-régularité de f en découle.

#### <span id="page-140-0"></span>**6.3.4** Critère pour un anneau de caractéristique $m \neq 0$

Pour passer à un module m, qui n'est pas une puissance de nombre premier, il suffit d'utiliser la proposition qui suit et le théorème des restes chinois.

**Proposition 52.** Une série formelle à coefficients dans un anneau produit de deux anneaux commutatifs est B-régulière si et seulement si ses deux séries composantes sont B-régulières.

Si nous utilisons un anneau commutatif de caractéristique  $m \neq 0$ , le critère général s'applique encore en supposant que le polynôme  $c_0$  est à coefficients dans le sous-anneau premier  $\mathbb{Z}/(m)$ . Ceci n'est pas une vaine généralisation puisque nous avons vu que toute suite automatique vérifie une équation de Mahler dont les coefficients sont dans le sous-anneau premier.

Théorème 29. Soient A un anneau commutatif næthérien de caractéristique

$$m = \prod_{k=1}^{K} p_k^{a_k}$$

et f une série formelle à coefficients dans A, qui vérifie une équation de Mahler

$$c_0(z)f(z) + c_1(z)f(z^B) + \dots + c_N(z)f(z^{B^N}) = b(z),$$

où b(z) est une série B-régulière.

Nous supposons que

- 1. le polynôme  $c_0$  est à coefficients dans  $\mathbb{Z}/(m)$ ;
- 2. le coefficient de plus bas degré de  $c_0$  est inversible dans  $\mathbb{Z}/(m)$ , id est

$$c_0(z) = Cz^{\gamma}q(z)$$

avec C inversible,  $\gamma \geq 0$  et g(0) = 1;

- 3. pour chaque nombre premier  $p_k$  l'une au moins des deux conditions suivantes est vérifiée :  $-p_k \mid B$ ,
  - pour chaque facteur irréductible  $g_i$  de g, il existe un nombre premier p', différent de  $p_k$ , tel que  $p' \mid B$  et  $p' \mid T(g_i, p_k)$ .

Alors f(z) est  $(\mathbb{Z}/(m), B)$ -régulière.

Exemple 91 : Soient  $\mathbb A$  un anneau commutatif nœthérien de caractéristique m>0 et  $f\in\mathbb A[[z]]$  une série formelle qui vérifie

 $z^{\gamma}(1+z)f(z) + c_1(z)f(z^B) + \dots + c_N(z)f(z^{B^N}) = b(z),$ 

avec un second membre B-régulier. Comme g(z) = 1 + z a pour période 2 modulo tout nombre premier différent de 2, la série f est B-régulière si B est pair et à la condition que les diviseurs premiers de B si B est impair.

EXEMPLE 92 : Considérons la suite d'entiers  $(u_n)_{n\geq 0}$  définie par les conditions initiales

$$u_0 = 0, \quad u_1 = 1$$

et la relation de récurrence

$$u_n = u_{n-1} + u_{n-2} + u_{\lfloor n/2 \rfloor}.$$

Clairement  $u_n$  est plus grand que le nombre de Fibonacci  $F_{n-1}$  et la série génératrice

$$u(z) = z + 2z^{2} + 4z^{3} + 8z^{4} + 14z^{5} + 26z^{6} + 44z^{7} + 78z^{8} + \cdots$$

n'est pas  $(\mathbb{Z},2)$ -régulière car ses coefficients ont une croissance trop forte. Par contre réduite modulo tout entier  $m \geq 2$  cette série est 2-régulière.

Si m est une puissance de 2, la caractéristique est p=2 et nous sommes dans le cas où p divise B. Ainsi u(z) est  $(\mathbb{Z}/(2^k),2)$ -régulière pour tout k.

Si m est une puissance d'un nombre premier impair p, les périodes des facteurs du polynôme  $1-z-z^2$  modulo p sont paires, comme nous allons le voir bientôt. Ainsi le second cas du théorème s'applique et u(z) est  $(\mathbb{Z}/(p^k),2)$ -régulière pour tout nombre premier impair p et tout k.

La série u(z) étant 2-régulière modulo tout nombre primaire, elle est 2-régulière modulo tout entier m > 2.

Il nous reste à démontrer notre assertion sur la période de  $1-z-z^2$  modulo un premier impair p. Si le polynôme  $1-z-z^2$  se factorise en  $(\alpha-z)(\beta-z)$  avec  $\alpha,\beta\in\mathbb{F}_p$ , les deux facteurs ont pour périodes les ordres de  $\alpha$  et  $\beta$  dans  $\mathbb{F}_p^*$ . Comme  $\alpha\beta=-1$  est dans le sous-groupe engendré par  $\alpha$  et  $\beta$ , ces ordres sont pairs. Si le polynôme  $1-z-z^2$  est irréductible sur  $\mathbb{F}_p$ , ses racines vérifient  $\zeta^2=\zeta+1$  et donc  $\zeta^{2p}=\zeta^p+1$ . Il en résulte que  $\zeta^p$  est l'une des deux racines de  $1-z-z^2$ . Si  $\zeta^p=\zeta$  alors  $\zeta$  est dans  $\mathbb{F}_p$ , ce qui est exclus. Il ne reste que la possibilité  $\zeta^p=-1/\zeta$  et  $\zeta^{p+1}=-1$ , ce qui fait que  $\zeta$  est d'ordre pair et la période de  $1-z-z^2$  est paire.

#### <span id="page-141-0"></span>6.3.5 Application aux partitions B-aires

Une partition B-aire est une partition d'entier dont tous les sommants sont des puissances de B. Par exemple les partitions ternaires de 16 sont  $1^{16}$ ,  $1^{13}3$ ,  $1^{10}3^2$ ,  $1^73^3$ ,  $1^43^4$ ,  $13^5$ ,  $1^79$ ,  $1^439$ ,  $13^29$  (l'écriture  $s^k$  signifie que le sommant s apparait k fois dans la partition;  $13^29$  désigne la partition 1+3+3+9). Si  $p_{B,n}$  est le nombre de partitions B-aires de l'entier n, nous avons donc  $p_{3,16}=9$ . Plus généralement la série génératrice  $p_B(z)$  de la suite  $(p_{B,n})_{n\in\mathbb{N}}$  est

$$p_B(z) = \sum_{n=0}^{+\infty} p_{B,n} z^n = \prod_{k=0}^{+\infty} \frac{1}{1 - z^{B^k}}$$

et elle vérifie l'équation de Mahler

$$(1-z) p_B(z) = p_B(z^B).$$

**Proposition 53.** La série des partitions B-aires,  $p_B(z)$ , est B-régulière modulo m si et seulement si chaque diviseur premier de m divise B.

Demonstration ´ . Comme g(z) = 1−z a pour p´eriode 1 quel que soit l'anneau utilis´e, la deuxi`eme condition du crit`ere ne fournit rien. Mais la premi`ere donne la B-r´egularit´e. Inversement si la s´erie est B-r´eguli`ere modulo m, elle est B-r´eguli`ere modulo un diviseur premier p de m. D'apr`es la proposition [50,](#page-138-0) il est n´ecessaire que chacun de ces p divise B.

Exemple 93 : La s´erie g´en´eratrice des partitions 6-aires est 6-r´eguli`ere modulo tous les entiers de la forme 2 k3 ` .

Exemple 94 : La suite du nombre de partitions binaires r´eduite modulo une puissance de 2 est 2-r´eguli`ere. Voici la suite (p2,n) r´eduite modulo 8 (chaque ligne comporte 64 termes). La pauvret´e du nombre de blocs de taille donn´ee, typique des suites automatiques [\[20\]](#page-228-11), saute aux yeux.

> 11 2244662266442244664422662244662266442266224466442244662266442244 6644226622446644224466226644226622446622664422446644226622446622 6644226622446644224466226644226622446622664422446644226622446644 2244662266442244664422662244662266442266224466442244662266442244 6644226622446644224466226644226622446622664422446644226622446644 2244662266442244664422662244662266442266224466442244662266442266 2244662266442244664422662244662266442266224466442244662266442244 6644226622446644224466226644226622446622664422446644226622446622 6644226622446644224466226644226622446622664422446644226622446644 2244662266442244664422662244662266442266224466442244662266442266 2244662266442244664422662244662266442266224466442244662266442244 6644226622446644224466226644226622446622664422446644226622446644 2244662266442244664422662244662266442266224466442244662266442244 6644226622446644224466226644226622446622664422446644226622446622 6644226622446644224466226644226622446622664422446644226622446644 2244662266442244664422662244662266442266224466442244662266442244 6644226622446644224466226644226622446622664422446644226622446644 2244662266442244664422662244662266442266224466442244662266442266 2244662266442244664422662244662266442266224466442244662266442244 6644226622446644224466226644226622446622664422446644226622446644 . . .

La suite (p2,n) r´eduite modulo 8 peut ˆetre d´efinie grˆace au 2-automate

$$A_0 = \begin{pmatrix} 0 & 0 & 0 & 0 & 0 & 0 & 0 & 0 \\ \mathbf{1} & 0 & 0 & 0 & 0 & 0 & 0 & 0 \\ 0 & \mathbf{1} & 0 & 0 & 0 & \mathbf{1} & 0 \\ 0 & 0 & 0 & \mathbf{1} & 0 & 0 & 0 & 0 \\ 0 & 0 & \mathbf{1} & 0 & 0 & 0 & 0 & 0 \\ 0 & 0 & 0 & 0 & 0$$

$$\lambda = \left(\begin{array}{cccccccccccccccccccccccccccccccccccc$$

En particulier une l´eg`ere ´etude de cet automate montre que la valeur de p2,2<sup>n</sup> modulo 8 ne d´epend que de la parit´e de la valuation dyadique, v2(n), et de la somme des bits de n , s2(n), comme indiqu´e ci-apr`es.

| v2(n)<br>s2(n) | pair | impair |
|----------------|------|--------|
| pair           | 6    | 4      |
| impair         | 2    | 4      |

Ceci est `a rapprocher des congruences de Churchhouse [\[19\]](#page-228-16), qui relient p2(4n) et p2(n). La preuve de R¨odseth [\[7,](#page-228-17) p. 161] utilise clairement le op´erateurs de section et revient `a chercher des relations de d´ependance dans le module stable engendr´e par p2(z) modulo une puissance de 2.

#### <span id="page-143-0"></span>6.4 Corps alg´ebriquement clos

Pour appliquer le crit`ere g´en´eral dans un corps alg´ebriquement clos K, dont la caract´eristique est nulle ou ne divise pas B, nous cherchons des conditions sur les pˆoles des

$$S_{r_K}\left(\frac{1}{g}\left(S_{r_{K-1}}\frac{1}{g}\cdots S_{r_1}\frac{1}{g}\right)\right).$$

Th´eor`eme 30. Soient K un corps alg´ebriquement clos, dont la caract´eristique est nulle ou ne divise pas B, et f une s´erie formelle `a coefficients dans K, v´erifiant une ´equation de Mahler

$$c_0(z)f(z) + c_1(z)f(z^B) + \dots + c_N(z)f(z^{B^N}) = b(z)$$

dans laquelle c<sup>0</sup> est non nul et b est une s´erie B-r´eguli`ere.

Si c<sup>0</sup> n'a comme racines (hormis 0) que des racines de l'unit´e dont l'ordre n'est pas premier avec B, alors f est B-r´eguli`ere.

Pr´ecisons que le mot ordre est pris au sens de la th´eorie des groupes. Une racine d'ordre a est donc ici une racine primitive a-i`eme de l'unit´e.

Demonstration ´ . Posons, comme d'habitude,

$$c_0(z) = Cz^{\gamma}g(z)$$

et soit Z l'ensemble des racines de g. Il engendre un sous ensemble stable par (z 7→ z <sup>B</sup>) et fini, B, dont nous supposons, pour la commodit´e de la d´emonstration, qu'il ne comporte qu'un cycle C.

L'hypoth`ese est que les racines de g, les ´el´ements de Z, sont dans B mais pas dans C. En effet un nombre, m, qui est premier avec B divise un B` − 1 (car B est dans le groupe des inversibles modulo m). Ainsi un entier qui n'est pas premier avec B s'´ecrit bm, o`u b a des facteurs premiers qui sont des facteurs premiers de B et divise un B<sup>k</sup> (k ≥ 1), et m divise un B` − 1 (` ≥ 1).

Nous allons appliquer le crit`ere g´en´eral, en montrant que les

$$S_{r_K}\cdots S_{r_1}\left(\frac{1}{g(z^{B^{K-1}})\cdots g(z^B)g(z)}\right),$$

avec K ≥ 1 et 0 ≤ r<sup>k</sup> < B, sont dans l'espace vectoriel, de dimension (µ + 1)Card B, constitu´e des fractions rationnelles de partie enti`ere nulle, dont les pˆoles sont dans B et ont un ordre plus petit que µ, si µ est l'ordre maximum des racines de g. L'id´ee est fort simple : l'op´erateur de Mahler ´eloigne les racines du cycle et les op´erateurs de section les en rapprochent. L'hypoth`ese va permettre de contrˆoler les ordres de multiplicit´e.

Soient Z<sup>k</sup> l'ensemble des racines B<sup>k</sup> -i`emes des ´el´ements de Z et B<sup>k</sup> la r´eunion de B et des Z` pour ` = 1, · · · , k. Les racines α de g(z B` ) sont les ´el´ements de Z` et ont pour ordre celui de leur p`ere d'ordre `, α B` , comme racine de g. Donc

$$g(z^{B^{K-1}})\cdots g(z^B)g(z)$$

a des racines qui sont dans Z ∪ Z<sup>1</sup> · · · ∪ ZK−1. De plus ces racines ont une multiplicit´e inf´erieure `a µ. En appliquant un op´erateur de B-section Sr<sup>1</sup> , les racines font toutes un pas vers le cycle C et prennent la place de leur p`ere. Elles re¸coivent comme ordre le maximum des ordres de leur fratrie, donc au plus µ pour les p`eres des ´el´ements de Z comme pour les ´el´ements de Z ∪ Z<sup>1</sup> ∪ · · · ∪ ZK−2. En appliquant ensuite Sr<sup>2</sup> , · · · , Sr<sup>K</sup> , toutes les racines vont revenir dans B (et mˆeme B priv´e des ´el´ements les plus ´eloign´es du cycle). En outre les ordres de multiplicit´e sont toujours major´es par µ et cette borne sera atteinte si K est assez grand, car tous les ´el´ements de C ont alors un ordre qui vaut µ.

Exemple 95 : Appelons I<sup>n</sup> (respectivement Pn) le nombre de coefficients binomiaux impairs (resp. pairs) dans la ligne d'indice n du triangle de Pascal. Les deux s´eries g´en´eratrices associ´ees sont respectivement (s(n) est la somme des bits de n) [\[66\]](#page-230-15)

$$I(z) = \sum_{n\geq 0} 2^{s(n)} z^n = \prod_{k\geq 0} \left(1 + 2z^{2^k}\right),$$

$$P(z) = \sum_{n \ge 0} (n + 1 - 2^{s(n)}) z^n = \frac{1}{(1 - z)^2} - I(z).$$

Les deux s´eries sont 2-r´eguli`eres parce que I(z) et 1/(1 − z) 2 le sont [\[6,](#page-228-9) p. 188], d'ailleurs I(z) v´erifie

$$I(z) = (1+2z)I(z^2)$$

et le crit`ere s'applique, mais P(z) v´erifie

$$(1-z^2)^2 P(z) = (1-z^2)^2 (1+2z)P(z^2) + z^2$$

et le crit`ere ne convient pas.

Cependant l'´equation minimale homog`ene de P(z) est

$$z^{2}P(z) - [(1+z^{2})^{2} + z^{2}(1+2z)]P(z^{2}) + (1+z^{2})^{2}(1+2z^{2})P(z^{4}) = 0$$

et les conditions d'application du crit`ere sont satisfaites.

Exemple 96 : Si B vaut 2, les racines de l'unit´e qui nous int´eressent sont celles qui ont un ordre pair, c'est-`a-dire −1, i, −i, −j, −j 2 , etc. Ainsi une s´erie formelle f v´erifiant

$$(1+z)f(z) + c_1(z)f(z^2) + \dots + c_N(z)f(z^{2^N}) = 0$$

est 2-r´eguli`ere, le prototype ´etant 1 − z.

Exemple 97 : Toujours avec B = 2, consid´erons la suite (un) d´efinie par

$$u_0 = 0, \quad u_1 = 1, \quad u_2 = 2$$

et la relation de r´ecurrence

$$u_n = -u_{n-3} + u_{\lfloor n/2 \rfloor}$$
, pour  $n \ge 3$ .

Sa s´erie g´en´eratrice est solution de

$$(1+z^3)u(z) = (1+z)u(z) + z(1+z)$$

c'est-`a-dire

$$(1 - z + z^2)u(z) = z + u(z^2),$$

donc est (Z,2)-r´eguli`ere, puisque les racines du coefficient c0(z) = 1 − z + z 2 sont les racines de l'unit´e d'ordre 6.

Une fois de plus les conditions du th´eor`eme ne sont que suffisantes. Cependant le r´esultat obtenu est le meilleur possible, si nous nous limitons `a consid´erer le coefficient c0(z).

Proposition 54. Si certaines racines de c0(z) ne sont pas des racines de l'unit´e ou sont des racines de l'unit´e dont l'ordre est premier avec B, le produit infini

$$f(z) = \prod_{k \ge 0} \frac{1}{c_0(z^{B^k})}$$

v´erifie l'´equation

$$c_0(z)f(z) = f(z^B)$$

mais n'est pas B-r´egulier.

Demonstration ´ . Pour obtenir ce r´esultat, nous utilisons encore la formule

$$S_{r_K} \cdots S_{r_1} f(z) = \left( S_{r_K} \cdots S_{r_1} \prod_{0 \le k < K} \frac{1}{c_0(z^{B^k})} \right) f(z).$$

Si c0(z) poss`ede des racines qui ne sont pas racines de l'unit´e, nous consid´erons l'une d'elles, α, dont aucune des puissances B-i`emes it´er´ees α <sup>B</sup>, α B<sup>2</sup> , . . . n'est racine de c0(z). Alors

$$S_{r_K} \cdots S_{r_1} \frac{1}{c_0(z) \cdots c_0(z^{B^{K-1}})}$$

admet pour pˆole α B<sup>K</sup> et en faisant varier K, nous obtenons une infinit´e de pˆoles. L'ensemble de ces fractions rationnelles ne peut pas ˆetre dans un module de type fini car il n'y aurait alors qu'un ensemble fini de pˆoles.

Si c0(z) n'a comme racines que des racines de l'unit´e mais dont l'une au moins a un ordre premier avec B, nous consid´erons une telle racine α. Pour K assez grand la fraction

$$S_{r_K} \cdots S_{r_1} \frac{1}{c_0(z) \cdots c_0(z^{B^{K-1}})}$$

admet pour pˆoles tous les ´el´ements du B-cycle d´efini par α. Ici nous utilisons donc un ensemble fini de pˆoles, mais en faisant croˆıtre K, nous augmentons ind´efiniment les ordres de ces pˆoles et ceci empˆeche `a nouveau que ces fractions restent dans un module de type fini.

Dans le cas o`u le corps de r´ef´erence est le corps des nombres complexes, nous pouvons aussi employer des arguments de croissance. Par exemple, si a est premier avec B, le produit infini

$$\prod_{k=0}^{+\infty} \frac{1}{\Phi_a(z^{B^k})},$$

o`u Φa(z) est le polynˆome cyclotomique d'indice a, n'est pas B-r´egulier car ses coefficients ne sont pas O(n <sup>α</sup>), mais ont une croissance en exp(ln<sup>2</sup> n) comme nous le verrons dans la troisi`eme partie.

#### <span id="page-145-0"></span>6.5 Diff´erents types de r´ecurrence

Les deux derniers chapitres ont ´et´e consacr´es au lien entre les r´ecurrences typiques des suites r´eguli`eres et les r´ecurrences mahl´eriennes. Notre but est ici de bien faire sentir au lecteur les diff´erences de nature entre ces types de r´ecurrence. Nous supposons que l'anneau de r´ef´erence est un corps et nous prenons souvent B = 2 pour simplifier.

Nous avons vu que les r´ecurrences typiques des s´eries r´eguli`eres relient un, u2n, u2n+1, u4n, . . . et que l'on peut imposer de prendre un syst`eme de relations, qui d'une part garantit que la suite est bien d´efinie et d'autre part n'est pas redondant. De plus la taille d'un tel syst`eme est exactement le rang de la s´erie augment´e de 1. En pratique il est bien rare que l'on parte d'un tel syst`eme.

Par exemple au code Gray est associ´e la fonction g qui `a un entier n associe la valeur en binaire standard de l'´ecriture Gray de n. On peut d´efinir cette fonction par les formules [\[32,](#page-229-16) chap. 3]

$$g(0) = 0$$
,  $g(2^k + n) = 2^k + g(2^k - 1 - n)$  si  $0 \le n < 2^k$ .

Comme la suite (g(n)) est 2-r´eguli`ere de rang 3, on peut aussi donner un syst`eme de 4 ´equations qui la d´efinit compl`etement,

$$\begin{array}{rcl} g(4n) & = & 2\,g(2n), \\ g(4n+1) & = & -4\,g(n)+3\,g(2n)+g(2n+1), \\ g(4n+2) & = & -4\,g(n)+g(2n)+3\,g(2n+1), \\ g(4n+3) & = & 2\,g(2n+1). \end{array}$$

Ce syst`eme est typique d'une suite 2-r´eguli`ere et correspond aux r´ecurrences dont nous avons parl´e dans le chapitre 3.

On peut aussi jouer sur le fait que la s´erie est de rang 3 pour obtenir une r´ecurrence d'une forme l´eg´erement diff´erente et moins syst´ematique,

$$\begin{array}{rcl} g(8n) & = & 4\,g(2n), \\ g(8n+1) & = & -4\,g(n)+5\,g(2n)+g(2n+1), \\ g(8n+2) & = & -2\,g(8n)+3\,g(8n+1), \\ g(8n+3) & = & -g(8n)+2\,g(8n+1), \\ g(8n+4) & = & 16\,g(n)-16\,g(2n)+6\,g(4n+1), \\ g(8n+5) & = & -g(8n)+g(8n+1)+g(8n+4), \\ g(8n+6) & = & g(8n)-g(8n+1)+g(8n+4), \\ g(8n+7) & = & 2\,g(8n)-2\,g(8n+1)+g(8n+4). \end{array}$$

Remarquons que si toutes les ´equations ´etaient de la mˆeme forme que les trois derni`eres, nous aurions affaire `a une s´erie rationnelle.

A cˆot´e de cela, nous avons rencontr´e des r´ecurrences mahl´eriennes `

$$u_n = \sum_{j=1}^{J} a_j u_{n-j} + \sum_{k=1}^{K} b_k u_{\lfloor n/2^k \rfloor} + \sum_{\ell=1}^{L} c_\ell u_{\lceil n/2^\ell \rceil} + \sum_{m=1}^{M} d_m u_{n/2^m},$$

o`u u<sup>x</sup> = 0 si x n'est pas entier naturel. Le fait d'utiliser des ux, ubx<sup>c</sup> ou udx<sup>e</sup> ne change rien qualitativement ; nous obtenons toujours une ´equation de Mahler,

$$(1 - a(z))u(z) = b(z) + \sum_{i=1}^{N} p_i(z)u(z^{2^i}),$$

pour la s´erie g´en´eratrice.

Nous avons vu que toute suite r´eguli`ere v´erifie une r´ecurrence mahl´erienne ; par exemple la suite (g(n)) associ´ee au code Gray est solution de la r´ecurrence

$$g(n) = -g(n-3)$$

<span id="page-147-0"></span>Figure 6.2

La suite du code Gray montre une r´ep´etition de motifs typique des suites B-r´eguli`eres. De plus l'aspect r´efl´echi du code Gray saute aux yeux.

$$+g(n/2) + 3g((n-1)/2) + 2g((n-2)/2) + 2g((n-3)/2) + 3g((n-4)/2) + g(n-5)/2)$$

$$+2g(n/4) + 2g((n-1)/4) + 2g((n-2)/4) + 2g((n-3)/4) + 2g((n-4)/4)$$

$$+2g((n-5)/4) + 2g((n-6)/4) + 2g((n-7)/4)$$

ou encore, avec un traitement par cas,

$$\begin{array}{rcl} g(4n) & = & -g(4n-3)+g(2n)+2\,g(2n-1)+3\,g(2n-2)+2\,g(n)+2\,g(n-1),\\ g(4n+1) & = & -g(4n-2)+3\,g(2n)+2\,g(2n-1)+g(2n-2)+2\,g(n)+2\,g(n-1),\\ g(4n+2) & = & -g(4n-1)+g(2n+1)+2\,g(2n)+3\,g(2n-1)+2\,g(n)+2\,g(n-1),\\ g(4n+3) & = & -g(4n)+3\,g(2n+1)+2\,g(2n)+g(2n-1)+2\,g(n)+2\,g(n-1). \end{array}$$

La pr´esence des termes en 4n − 3, 2n − 1, 2n − 2, . . . fait que ce syst`eme ne donne pas une r´ecurrence typique de s´eries 2-r´eguli`eres et est donc qualitativement diff´erent du premier que nous avons donn´e.

Ce dernier chapitre avait pour but de formuler une r´eciproque, c'est-`a-dire de caract´eriser les r´ecurrences mahl´eriennes qui peuvent s'´ecrire sous forme de r´ecurrence r´eguli`ere. Nous avons essentiellement rencontr´e trois cas. D'abord le cas facile : si la r´ecurrence est de la forme

$$u_n = c_{1,0} u_{n/2} + c_{1,1} u_{(n-1)/2} + \dots + c_{2,0} u_{n/4} + \dots$$

alors la suite est 2-r´eguli`ere. Ensuite la g´en´eralisation directe du th´eor`eme de Christol, Kamae, Mend`es France et Rauzy : si le corps est fini et si sa caract´eristique divise B, alors la suite est Br´eguli`ere. Enfin plusieurs cas (corps fini ou corps alg´ebriquement clos), que nous pouvons regrouper en un seul : si la relation de r´ecurrence lin´eaire

$$r_n = a_1 r_{n-1} + a_2 r_{n-2} + \dots + a_m r_{n-m}$$

d´efinit des suites p´eriodiques et si la p´eriode T n'est pas premi`ere avec B, alors la suite est Br´eguli`ere. Cette formulation est r´eductrice, car les pˆoles des fractions rationnelles utilis´ees ne sont pas n´ecessairement simples et les suites peuvent avoir une complexit´e un peu plus grande que la simple p´eriodicit´e. Cependant ce dernier cas et cette image nous semblent exprimer au mieux la nature des suites B-r´eguli`eres. Elles v´erifient des relations de r´ecurrence perturb´ees par rapport au cas classique,

$$u_n = a_1 u_{n-1} + a_2 u_{n-2} + \dots + a_m u_{n-m} + c_{1,0} u_{n/B} + c_{1,1} u_{(n-1)/B} + \dots,$$

mais la perturbation est en r´esonance avec la r´ecurrence classique. Il en r´esulte que les suites Br´eguli`eres ont un comportement qui, au premier abord, peut sembler p´eriodique parce qu'il y a une r´ep´etition de motifs. Cet aspect est bien sensible sur la figure [6.2,](#page-147-0) qui illustre la fonction g du code Gray.

# <span id="page-150-0"></span>Troisième partie Aspect asymptotique

Le comportement asymptotique des suites mahl´eriennes est fondamental en analyse d'algorithmes, o`u abondent les r´ecurrences diviser pour r´egner, comme dans le tri-fusion, les r´eseaux de tri ou la transformation de Fourier discr`ete. La combinatoire fournit aussi des suites mahl´eriennes dont l'´etude asymptotique a suscit´e de nombreuses recherches, par exemple celles li´ees aux partitions binaires ou aux d´enombrements en rapport avec l'´ecriture binaire des entiers. En toute g´en´eralit´e ces suites ont un comportement complexe et des variations souvent violentes, mais les exemples issus de la nature se laissent apprivoiser et montrent un comportement assez r´egulier.

On peut distinguer essentiellement deux classes. D'un cˆot´e sont les suites `a croissance lente, c'est-`a-dire ici de type polynomial. Cette classe comprend avant tout les suites B-r´eguli`eres. Un des points frappants de leur comportement est la pr´esence de fluctuations p´eriodiques, qui se traduit par une autosimilitude de leur graphe. D'autre part sont des suites `a croissance rapide, soit de type exponentiel comme les suites rationnelles, soit de type subexponentiel mais surpolynomial en exp(ln<sup>2</sup> n). Ce dernier type est math´ematiquement le plus int´eressant de cette classe, par les techniques qu'il utilise. Ici encore on rencontre des fluctuations p´eriodiques, mais il se pr´esente une superposition entre l'invariance par changement d'´echelle et une p´eriodicit´e de nature arithm´etique.

Notre approche est fond´ee sur un th´eor`eme de factorisation qui am`ene `a ´etudier d'abord les s´eries B-r´eguli`eres puis des produits infinis mahl´eriens. Pour celles-ci les m´ethodes de th´eorie analytique des nombres et sp´ecialement les formules de Mellin-Perron permettent d'obtenir des d´eveloppements asymptotiques complets moyennant quelques conditions techniques qui sont r´ealis´ees dans la pratique. Le dernier chapitre, le chapitre 8, illustre le cas des produits infinis. Une m´ethode de col dans le contexte d'une infinit´e de cols, coupl´ee avec une analyse locale fond´ee sur la transformation de Mellin, fournit un d´eveloppement asymptotique complet. On peut parler de m´ethode du cercle `a la Hardy et Ramanujan, mais les d´eveloppements analytiques sont tr`es diff´erents.

La complexit´e des suites mahl´eriennes exclut la possibilit´e de ramener syst´ematiquement leur comportement `a un petit nombre de formes asymptotiques classiques, comme pour les fonctions rationnelles, alg´ebriques ou holonomes. Cependant nous d´ecrivons un certain nombre de cadres typiques dans lesquels l'analyse asymptotique est r´ealisable et ces cas sont les plus importants dans les applications rencontr´ees jusqu'ici.

## <span id="page-154-0"></span>Chapitre 7

## Asymptotique des suites mahl´eriennes

Le but de ce chapitre est de pr´esenter quelques id´ees g´en´erales utiles dans l'´etude du comportement asymptotique des suites mahl´eriennes `a valeurs complexes. En pratique nous aurons souvent affaire `a des suites `a valeurs rationnelles voire enti`eres. Toute s´erie mahl´erienne est le quotient d'une s´erie B-r´eguli`ere et d'un produit infini et ce th´eor`eme de structure conduit `a une classification un peu simpliste, mais qui permet d'attaquer le probl`eme. En premier lieu sont donc les s´eries B-r´eguli`eres, dont l'asymptotique a d´ej`a donn´e lieu a de nombreux exemples dans la litt´erature. Leur traitement repose soit sur des m´ethodes ´el´ementaires soit sur des techniques de la th´eorie analytique des nombres comme la formule de Perron. Les deux approches sont compl´ementaires et si notre pr´ef´erence va clairement `a la seconde qui fait esp´erer un traitement unifi´e, il n'en reste pas moins que les techniques ´el´ementaires permettent de d´egrossir le probl`eme et de pr´eparer l'application de techniques plus sophistiqu´ees. Nous nous appesantissons sur deux points ; d'une part l'ordre de croissance des suites B-r´eguli`eres et l'abscisse de convergence de la s´erie de Dirichlet associ´ee, d'autre part le prolongement m´eromorphe de cette s´erie et la r´epartition de ses pˆoles. Ces quantit´es d´ependent essentiellement des valeurs propres des matrices d'une repr´esentation lin´eaire.

Le domaine des produits infinis mahl´eriens, Q 1/φ(z B<sup>k</sup> ), est moins bien d´efrich´e. Certains types sont surabondamment repr´esent´es alors que d'autres semblent avoir ´et´e neglig´es jusqu'ici. On rencontre deux cas dans la nature. Dans le premier, le polynˆome φ(z) n'a que des racines de module strictement plus petit que 1 et le produit infini d´efinit une fonction m´eromorphe dans le disque unit´e, dont les pˆoles s'agglutinent sur le cercle unit´e. Ce cas, que nous baptisons cas interne, est sans grand myst`ere et la m´ethode de soustraction des singularit´es [\[42,](#page-229-19) chap. 11] suffira `a le traiter. Le second, le cas modulaire dans lequel les racines du polynˆome φ(z) sont de module 1, se r´eduisait jusqu'ici `a l'exemple des partitions B-aires d'entiers. Ce sujet a d´ej`a ´et´e ´etudi´e par de nombreux auteurs, comme K. Mahler et ceci justifie en partie que nous appelions mahl´eriennes les s´eries qui nous occupent. Le dernier chapitre, qui est le fruit d'une collaboration avec Ph. Flajolet et l'application de ses id´ees, prolonge les travaux de N. G. De Bruijn sur ce sujet. Comme on le voit, ceci n'´epuise pas les possibilit´es et nous introduisons aussi le cas externe, pour lequel nous ne donnons qu'un r´esultat grossier.

#### <span id="page-154-1"></span>7.1 Classification

D'apr`es l'´etude men´ee au chapitre 3, l'´equation minimale d'une s´erie mahl´erienne,

$$c_0(z)f(z) + c_1(z)f(z^B) + \dots + c_N(z)f(z^{B^N}) = b(z),$$

#### CHAPITRE 7. ASYMPTOTIQUE DES SUITES MAHLERIENNES ´

a un coefficient c0(z) qui n'est pas nul et sa r´esolution se scinde en deux parties : d'abord le traitement d'un syst`eme lin´eaire qui donne la dimension de l'espace des solutions et la partie basse des solutions puis l'application d'une r´ecurrence mahl´erienne qui permet de calculer autant de termes que l'on veut de la partie haute. On peut encore dire que cette deuxi`eme phase est la recherche d'un point fixe par it´eration d'un op´erateur contractant dans l'espace des s´eries formelles et il en r´esulte que les solutions d´efinissent des fonctions m´eromorphes dans le disque unit´e, qui ne peuvent avoir comme pˆoles que les z´eros du coefficient c0(z) et leurs racines B-i`emes it´er´ees. Nous allons ´etendre et pr´eciser ce r´esultat en insistant particuli`erement sur l'analyticit´e des solutions.

Soit donc une s´erie mahl´erienne f(z) solution de l'´equation

$$c_0(z)f(z) + c_1(z)f(z^B) + \dots + c_N(z)f(z^{B^N}) = b(z)$$

dans laquelle c0(z) est non nul, les ck(z) sont des polynˆomes et b(z) est une s´erie B-r´eguli`ere. En reprenant les notations employ´ees dans la preuve du th´eor`eme [6](#page-51-0) page , o`u nous nous limitions `a prendre pour b(z) un polynˆome, nous avons

$$f(z) = \underline{f}(z) + z^{D-\delta_0+1}F(z),$$

si f(z) d´esigne la partie basse et F(z) la partie haute de f(z). Cette partie haute v´erifie l'´equation contractante

$$C_0(z)F(z) = E(z) + \sum_{k=1}^{N} z^{\lambda_k} C_k(z)F(z^{B^k}),$$

dans laquelle les λ<sup>k</sup> sont sup´erieurs ou ´egaux `a 1, les C<sup>k</sup> ont une valuation nulle et E(z) est une s´erie B-r´eguli`ere.

Rappelons que nous avons d´efini une famille de polynˆomes, qui devient ici une famille de s´eries B-r´eguli`eres, (uw) de valuation nulle et une famille d'entiers (nw) index´ees par les mots sur [1, N], en posant, si E(z) est de valuation β et E(z) = z <sup>β</sup>E˜(z),

$$u_{\epsilon}(z) = \tilde{E}(z), \quad u_{kw}(z) = C_k(z)u_w(z^{B^k}),$$
  
 $n_{\epsilon} = \beta, \quad \text{et} \quad n_{kw} = \lambda_k + Bn_w.$ 

Ainsi la partie haute s'exprime formellement par

$$F(z) = \sum_{w \in [1,N]^*} \frac{z^{n_w} u_w(z)}{\prod_{j=0}^{|w|} C_0(z^{B^j})},$$

la somme ´etant index´ee par les mots w sur l'alphabet [1, N].

Posons maintenant

$$\rho C_0(z) = \Gamma(z),$$

de fa¸con que Γ(0) = 1 et soit

$$G(z) = F(z) \prod_{j \ge 0} \Gamma(z^{B^j}).$$

Le produit infini Q Γ(z B<sup>j</sup> ) est B-r´egulier et d´efinit une fonction analytique dans le disque unit´e. Quant `a la s´erie G(z), elle est donn´ee par le d´eveloppement

$$G(z) = \sum_{w \in [1,N]^*} z^{n_w} u_w(z) \, \rho^{|w|+1} \prod_{j>|w|} \Gamma(z^{B^j})$$

et définit une fonction analytique dans le disque unité, car elle converge normalement dans tout disque centré à l'origine et de rayon  $\rho < 1$ , comme on le voit par de grossières majorations du même type que celles de la page 48. D'autre part G(z) satisfait l'équation

$$G(z) = \rho E(z) \prod_{j \ge 1} \Gamma(z^{B^j}) + \sum_{k=1}^N z^{\lambda_k} \left[ C_k(z) \prod_{1 \le j < k} \Gamma(z^{B^j}) \right] G(z^{B^k}).$$

Cette équation mahlérienne ressortit au critère facile du chapitre 6, car le coefficient de G(z) est 1 et le second membre est B-régulier comme produit de la série B-régulière  $\rho E(z)$  et d'un produit infini évidemment B-régulier. La série G(z) est donc B-régulière.

La série f(z), qui était notre point de départ, s'écrit

$$f(z) = \underline{f}(z) + z^{D - \delta_0 + 1} \frac{G(z)}{\prod_{j \ge 0} \Gamma(z^{B^j})}.$$

En réduisant au même dénominateur, nous obtenons, avec

$$H(z) = \underline{f}(z) \prod_{j \ge 0} \Gamma(z^{B^j}) + z^{D - \delta_0 + 1} G(z),$$

la formule

$$f(z) = \frac{H(z)}{\prod_{j \ge 0} \Gamma(z^{B^j})}.$$

Comme la série H(z) est évidemment B-régulière et analytique dans le disque unité, nous aboutissons ainsi à un théorème de structure des séries mahlériennes.

**Théorème 31** (Théorème de structure). Une série mahlérienne est le quotient d'une série et d'un produit infini qui sont B-réquliers et analytiques dans le disque unité.

 $Si\ f(z)$  est solution de l'équation mahlérienne

$$c_0(z)f(z) + c_1(z)f(z^B) + \dots + c_N(z)f(z^{B^N}) = b(z),$$

où  $c_0(z) \neq 0$ , les  $c_k(z)$  sont des polynômes et b(z) est une série mahlérienne, alors il existe une série B-réqulière H(z) telle que

$$f(z) = \frac{H(z)}{\prod_{j>0} \Gamma(z^{B^j})},$$

en notant  $c_0(z) = \rho z^{\delta_0} \Gamma(z)$ , avec  $\rho \neq 0$  et  $\Gamma(0) = 1$ ,

Nous avons légérement modifié l'étude de la page 48 en n'imposant pas que b(z) soit un polynôme, mais seulement une série B-régulière. Bien entendu, toute série mahlérienne vérifie une équation homogène et nous pourrions imposer b(z) = 0. Autoriser une plus grande complexité dans le second membre permet d'abaisser l'ordre de l'équation et évite d'introduire des racines parasites dans le coefficient  $c_0(z)$ .

<span id="page-157-1"></span>Figure 7.1

La suite (e11(n)) associe `a un entier le nombre d'occurrences du motif 11 dans son ´ecriture binaire. Son comportement asymptotique est bien difficile `a d´ecrire mˆeme si l'on comprend sa structure globale. Le graphique fait sentir une certaine p´eriodicit´e en lgn, si l'on superpose, avec un changement d'echelle ad´equat, les tranches limit´ees par deux puissances de 2 cons´ecutives.

#### <span id="page-157-0"></span>7.2 S´eries B-r´eguli`eres

La classification qui est le cadre de ce chapitre confine pour beaucoup la difficult´e dans l'´etude des suites r´eguli`eres, puisque pour les trois autres cas nous disposons d'une expression explicite en produit infini. D'ailleurs on peut `a bon droit s'interroger sur la pertinence d'un d´eveloppement asymptotique pour certaines suites `a l'aspect assez chaotique comme la suite (e11(n)) qui donne le nombre d'apparitions du motif 11 dans l'´ecriture binaire d'un entier n (cf. figure [7.1\)](#page-157-1).

En pratique on est amen´e `a lisser ces suites par application de l'op´erateur de sommation. Par exemple la suite (ν(n)) qui donne la somme des bits d'un entier a des variations violentes mais la suite (S(n)) qui repr´esente la somme de tous les bits des entiers entre 1 et n a un comportement assez lisse puisque [\[27\]](#page-229-20)

$$S(n) = \frac{1}{2} n \lg n + o(n \lg n).$$

Remarquons d'abord qu'une suite r´eguli`ere (un) v´erifie u<sup>n</sup> = O(n <sup>α</sup>) pour un certain α [\[6\]](#page-228-9). Cette majoration permet de consid´erer la s´erie de Dirichlet

$$u(s) = \sum_{n=1}^{+\infty} \frac{u_n}{n^s}.$$

Une technique utilis´ee syst´ematiquement par Flajolet et alii [\[33,](#page-229-21) [34\]](#page-229-22), dans l'´etude de certaines sommes li´ees aux d´eveloppements binaires et qui sont en fait des suites 2-r´eguli`eres, consiste `a invoquer la formule de Perron [8, 68] dans la version

$$\sum_{1 \le k \le n} \left( 1 - \frac{k}{n} \right) v_k = \frac{1}{2i\pi} \int_{c-i\infty}^{c+i\infty} v(s) n^s \frac{ds}{s(s+1)}.$$

Idéalement cette formule s'applique à la série génératrice des différences secondes et les singularités de l'intégrande sont connues, ce qui permet par des calculs de résidus d'obtenir une série asymptotique comme approximation de  $u_n$ . Dans les bons cas ce développement est même convergent.

En pratique v(s) est plutôt la série génératrice des différences premières et on a donc un développement asymptotique pour la fonction sommatoire de la suite  $(u_n)$ . Considérons par exemple [34, p. 8] le nombre  $\gamma_n$  de 1 dans la représentation en code Gray, le code binaire réfléchi, de l'entier n. La suite des différences arrière  $\delta_n = \gamma_n - \gamma_{n-1}$  vérifie  $\delta_{2k} = \delta_k$  et  $\delta_{2k+1} = (-1)^k$ . Sa série de Dirichlet est donc

$$\delta(s) = \frac{2^s L(s)}{2^s - 1}$$
 avec  $L(s) = \sum_{k=0}^{+\infty} \frac{(-1)^k}{(2k+1)^s}$ .

D'après la formule de Perron, la fonction sommatoire

$$G_N = \sum_{n < N} \gamma_n$$

est donnée par

$$G_N = \frac{N}{2i\pi} \int_{2-i\infty}^{2+\infty} \frac{2^s L(s)}{2^s - 1} N^s \frac{ds}{s(s+1)}.$$

L'intégrande est méromorphe avec un pôle double en 0 de résidu

$$\frac{1}{2}\lg N + \lg\{\Gamma(1/4)/\Gamma(3/4)\} - \frac{3}{4} - \frac{1}{2\ln 2},$$

un pôle simple en chaque  $\chi_k = 2ik\pi/\ln 2$  et un pôle simple en -1. Rappelons que lg est le logarithme en base 2. On trouve ainsi

$$G_N = \frac{1}{2} N \lg N + N F(\lg N)$$

où F(u) est une fonction 1-périodique donnée par la série de Fourier

$$F(u) = 2\lg\Gamma\left(\frac{1}{4}\right) - \frac{3}{2} - \lg\pi + \frac{1}{\ln 2} \sum_{k \neq 0} \frac{L(\chi_k)}{\chi_k(\chi_k + 1)} \exp(2ik\pi u).$$

Evidemment la série de Fourier provient des pôles  $\chi_k$  et c'est leur disposition régulière qui produit une fonction périodique.

#### <span id="page-158-0"></span>7.2.1 Abscisse de convergence absolue

L'abscisse de convergence absolue de la série de Dirichlet et l'ordre de croissance de la suite sont liés et interviennent de façon importante dans l'application de la formule de Perron. Comme pouvait le faire penser [30], ces quantités dépendent des valeurs propres des matrices d'une représentation linéaire réduite de la suite.

**Définition 44.** Le rayon spectral,  $\rho(u)$  ou  $\rho$ , d'une suite B-régulière  $(u_n)$  est le maximum des rayons spectraux des matrices d'une représentation linéaire réduite  $A_0, A_1, \ldots, c$ 'est-à-dire le maximum des modules des valeurs propres des  $A_r$ . Si la suite est de rang N, l'infimum sur toutes les normes de  $\mathbb{C}^N$  du maximum des normes des matrices d'une représentation réduite,  $\max_r \|A_r\|$ , est noté  $\rho_+(u)$  ou  $\rho_+$ .

#### CHAPITRE 7. ASYMPTOTIQUE DES SUITES MAHLÉRIENNES

Cette définition est correcte parce que deux représentations linéaires réduites sont semblables : les spectres sont les mêmes et un changement de bases fait passer d'une norme à une autre. Remarquons d'ailleurs que l'utilisation de représentations linéaires non réduites ne fait qu'introduire des valeurs propres supplémentaires [13, p. 39] et augmente les normes.

Rappelons que  $\lambda_B(n)$  ou plus simplement  $\lambda(n)$  est le nombre de chiffres de l'écriture de l'entier n en base B et que  $\lambda(n)$  vaut  $\log_B n$  à 1 près. En conséquence  $\rho^{\lambda(n)}$  est équivalent à l'infini à  $n^{\log_B \rho}$ .

**Proposition 55.** Une suite B-régulière de rang N et de représentation linéaire réduite  $A_0$ ,  $A_1$ , ...,  $\lambda$ ,  $\gamma$ , satisfait

$$|u_n| \le ||\lambda|| ||\gamma|| \rho_+(u)^{\lambda(n)}$$
.

DÉMONSTRATION. Munissons l'espace  $\mathbb{C}^N$  d'une norme  $\| \|$ . La même notation,  $\| \|$ , désigne la norme induite sur les endomorphismes de  $\mathbb{C}^N$ , c'est-à-dire les matrices de type  $N \times N$ , et sur le dual de  $\mathbb{C}^N$ , c'est-à-dire les matrices lignes. Si un entier n s'écrit en base B

$$\tilde{n} = \epsilon_{\ell} \cdots \epsilon_{0}$$

le terme d'indice n de la suite vaut

$$u_n = \lambda A_{\epsilon_0} \cdots A_{\epsilon_0} \gamma$$

et une majoration brutale donne

$$|u_n| \le ||\lambda|| ||A_{\epsilon_\ell}|| \cdots ||A_{\epsilon_0}|| ||\gamma||,$$

c'est-à-dire

$$|u_n| \le ||\lambda|| ||\gamma|| \prod_{0 \le r < B} ||A_r||^{|\tilde{n}|_r}.$$

Il suffit alors de majorer chaque norme  $||A_r||$  par la plus grande d'entre elles. De plus le raisonnement est indépendant de la norme de  $\mathbb{C}^N$  utilisée, ce qui permet de majorer encore par la borne inférieure des majorants obtenus.

Ce résultat est décevant car les exemples tirés de la nature faisaient plutôt espérer un énoncé du type suivant.

Une suite B-régulière  $(u_n)$  de rayon spectral  $\rho(u)$  vérifie, pour tout  $\epsilon > 0$ , une inégalité

$$|u_n| \le C[\rho(u) + \epsilon]^{\lambda(n)},$$

où C est une constante qui dépend de  $\epsilon$  mais pas de n.

Cependant cet énoncé simple et de bon goût est faux, comme le montre l'exemple suivant.

Exemple 98 : Considérons la suite 2-régulière  $(u_n)$  définie par la représentation linéaire non standard (nous supposons  $\alpha$  et  $\beta$  non nuls),

$$A_0 = \begin{pmatrix} 1 & 0 & 0 \\ 0 & 0 & \alpha \\ 0 & 0 & 0 \end{pmatrix}, \quad A_1 = \begin{pmatrix} 0 & 0 & 0 \\ 0 & 0 & 0 \\ 1 & \beta & 0 \end{pmatrix},$$

$$\lambda = \left( \begin{array}{ccc} 0 & 0 & 1 \end{array} \right), \quad \gamma = \left( \begin{array}{c} 1 \\ 0 \\ 0 \end{array} \right).$$

Comme on le voit, cette représentation est fondée sur l'utilisation de matrices nilpotentes. Avec  $r = \alpha \beta$ , la série génératrice ordinaire est

$$f(z) = z + z^{2} + z^{4} + rz^{5} + z^{8} + rz^{10} + z^{16} + rz^{20} + r^{2}z^{21} + z^{32}$$

$$+rz^{40}+r^2z^{42}+z^{64}+rz^{80}+r^2z^{84}+r^3z^{85}+\cdots$$

et son rang est 4. Nous préférons employer une représentation standard comme

$$A_0 = \begin{pmatrix} 1 & 0 & 0 & 0 \\ 0 & 0 & 0 & 0 \\ 0 & 1 & 0 & 0 \\ 0 & 0 & 1 & 1 \end{pmatrix}, \quad A_1 = \begin{pmatrix} 0 & 0 & 0 & 0 \\ 1 & 0 & r & 0 \\ 0 & 0 & 0 & 0 \\ 0 & 0 & 0 & 0 \end{pmatrix},$$

$$\lambda = \left( \begin{array}{cccc} 0 & 1 & 1 & 1 \end{array} \right), \quad \gamma = \left( \begin{array}{c} 1 \\ 0 \\ 0 \\ 0 \end{array} \right).$$

Le rayon spectral est évidemment 1. Les puissances de 2 fournissent la valeur 1; les entiers de la forme  $n=1+4+\cdots+4^k$  donnent  $u_n=r^k$  et le choix de  $\alpha$  et  $\beta$  est arbitraire. Il semble donc que la considération du rayon spectral ne soit pas adéquate.

Cependant en posant  $A'_0 = A_0 A_0$ ,  $A'_1 = A_0 A_1$ ,  $A'_2 = A_1 A_0$ ,  $A'_3 = A_1 A_1$ , nous obtenons une représentation linéaire standard en base 4, parce que la précédente est standard en base 2. Qui plus est cette nouvelle représentation est réduite. Les matrices

$$A_0' = \begin{pmatrix} 1 & 0 & 0 & 0 \\ 0 & 0 & 0 & 0 \\ 0 & 0 & 0$$

$$A_2' = \left( \begin{array}{cccc} 0 & 0 & 0 & 0 \ 1 & r & 0 & 0 \ 0 & 0 & 0 & 0 \ 0 & 0 & 0 & 0$$

donnent un rayon spectral, le maximum de 1 et |r|, qui correspond au bon ordre de croissance.

Ce dernier exemple montre qu'il peut être utile de considérer non seulement les représentations en base B mais aussi en base  $B^2$ ,  $B^3$ , etc. En augmentant la longueur des produits, on peut espérer faire croître le rayon spectral de la représentation et diminuer les normes. Le résultat précédent donne une majoration avec un nouveau et meilleur  $\rho_+$  qui vaut

$$\inf_{\ell} \inf_{\parallel \parallel} \max_{|w|=\ell} \|A_w\|^{1/\ell}.$$

Nous avons tendance à penser que ceci n'est pas trop loin du supremum sur  $\ell$  des rayons spectraux des représentations réduites en base  $B^{\ell}$ .

La recherche d'un minorant nécessite un petit rappel d'algèbre. Le passage à la forme normale de Jordan pour une matrice A revient à décomposer l'espace en une somme directe de sous-espaces stables par l'opérateur A. Précisément chaque bloc de taille t

$$J(\mu,t) = \begin{pmatrix} \mu & 1 & & & \\ & \mu & 1 & & & \\ & & \ddots & \ddots & & \\ & & & \mu & 1 & \\ & & & & \mu \end{pmatrix},$$

correspond à un sous-espace stable dans lequel l'opérateur induit par  $A - \mu I_t$  est nilpotent d'indice t. Ce sous-espace est A-cyclique, ou A-monogène suivant les auteurs, engendré par un vecteur  $\kappa$ .

#### CHAPITRE 7. ASYMPTOTIQUE DES SUITES MAHLERIENNES ´

Avec l'´ecriture que nous avons choisi pour le bloc J(µ, t), le vecteur κ est le dernier vecteur de base e<sup>t</sup> et la base est donn´ee par (A − µ)e<sup>t</sup> = et−1, (A − µ)et−<sup>1</sup> = et−2, etc. La pr´esence d'un tel bloc implique que (X − µ) <sup>t</sup> divise le polynˆome minimal de A. Pour ` plus grand que t, la puissance `-i`eme de J(µ, t) s'´ecrit

$$J(\mu,t)^{\ell} = \begin{pmatrix} \mu^{\ell} & \ell\mu^{\ell-1} & \binom{\ell}{2}\mu^{\ell-2} & \cdots & \binom{\ell}{t-1}\mu^{\ell-t+1} \\ & \mu^{\ell} & \ell\mu^{\ell-1} & \ddots & \\ & & \ddots & \ddots & \\ & & & \mu^{\ell} & \ell\mu^{\ell-1} \\ & & & & \mu^{\ell} \end{pmatrix}$$

et le terme dominant du point de vue asymptotique (µ 6= 0),

$$\binom{\ell}{t-1} \mu^{\ell-t+1} \underset{\ell \to +\infty}{\sim} \frac{1}{(t-1)! \mu^{t-1}} \mu^{\ell} \ell^{t-1},$$

est la composante de A`κ sur e<sup>1</sup> = (A − µ) <sup>t</sup>−1κ.

D´efinition 45. L'ordre de multiplicit´e, τ (u) ou τ , d'une suite B-r´eguli`ere (un) est la taille maximale des blocs de Jordan relatifs aux valeurs propres de module ρ(u) dans les formes normales de Jordan des matrices d'une repr´esentation lin´eaire r´eduite A0, A1, . . . de la suite. C'est encore le maximum des ordres de multiplicit´e dans les polynˆomes minimaux des A<sup>r</sup> des valeurs propres de module ρ(u).

<span id="page-161-0"></span>Exemple 99 : Consid´erons la suite (Tn) li´ee au coˆut du tri fusion dans le cas le pire. Elle admet la repr´esentation lin´eaire r´eduite et standard (cf. page )

$$A_0 = \begin{pmatrix} 0 & 0 & 4 & 4 & 12 \\ 1 & 0 & -5 & -8 & -16 \\ 0 & 0 & 1 & 0 & 0 \\ 0 & 1 & 2 & 5 & 6 \\ 0 & 0 & 0 & 0 & 1 \end{pmatrix}, \quad A_1 = \begin{pmatrix} 0 & 0 & -12 & -4 & -36 \\ 0 & 0 & 15 & 6 & 48 \\ 1 & 0 & -3 & -6 & -16 \\ 0 & 0 & -5 & -2 & -16 \\ 0 & 1 & 3 & 5 & 11 \end{pmatrix}$$

$$\lambda = \left( \begin{array}{cccc} 0 & 0 & 0 & 0 & 1 \end{array} \right), \quad \gamma = \left( \begin{array}{c} 1 \\ 0 \\ 0 \\ 0 \\ 0 \end{array} \right)$$

.

Les deux matrices A<sup>0</sup> et A<sup>1</sup> ont pour formes normales de Jordan

$$J_0 = \begin{pmatrix} 1 & 1 & 0 & 0 & 0 \\ 0 & 1 & 0 & 0 & 0 \\ 0 & 0 & 2 & 1 & 0 \\ 0 & 0 & 0 & 2 & 0 \\ 0 & 0 & 0 & 0 & 1 \end{pmatrix}, \quad J_1 = \begin{pmatrix} 0 & 0 & 0 & 0 & 0 \\ 0 & 1 & 1 & 0 & 0 \\ 0 & 0 & 1 & 0 & 0 \\ 0 & 0 & 0 & 2 & 1 \\ 0 & 0 & 0 & 0 & 2 \end{pmatrix}.$$

Pour chacune d'elles la valeur propre qui fournit le rayon spectral est 2 et il y a exactement un bloc de Jordan associ´e, qui est de taille 2. Ainsi la suite (Tn) a pour rayon spectral ρ = 2 et pour ordre de multiplicit´e τ = 2.

Il faut faire ici une petite remarque technique. Dans la partie 2, nous avons consid´er´e des suites B-r´eguli`eres (un) dont le premier terme u<sup>0</sup> n'avait aucune raison d'ˆetre nul. Ici nous consid´erons la série de Dirichlet associée et donc la suite  $(v_n)$  définie par  $v_0 = 0$  et  $v_n = u_n$  si  $n \ge 1$ . Ce changement modifie a priori le rang, les valeurs propres, les multiplicités de celles-ci, mais certainement pas le comportement asymptotique. Or nous sommes en train de relier celui-ci et celles-là. Une discussion similaire à celle de la page 72, où nous comparions les opérateurs  $S_0$  et  $S'_0$ , montre que la suite  $(v_n)$  admet une représentation  $A'_0$ ,  $A'_1$ , ...,  $\lambda'$ ,  $\gamma'$ , avec

$$A_0' = \begin{pmatrix} & A_0 & 0 \\ \hline & 1 \end{pmatrix}, \quad A_r' = \begin{pmatrix} & A_r & 0 \\ \hline & 0 \end{pmatrix},$$

pour 0 < r < B, si  $(u_n)$  admet la représentation linéaire  $A_0, A_1, \ldots, \lambda, \gamma$ . Il en résulte que le rang de  $(v_n)$  est à 1 près celui de  $(u_n)$ , car les deux suites jouent des rôles symétriques. Surtout le rayon spectral et la multiplicité sont conservés, car la valeur propre 1 figure déjà dans  $A_0$  et nous ajoutons seulement un bloc de Jordan de taille 1. D'ailleurs le nombre  $\rho_+(u)$  n'est pas modifié non plus. Plus généralement, cette argumentation montre que le fait de modifier les premiers termes de la suite  $(u_n)$  ne change pas les nombres  $\rho(u)$ ,  $\rho_+(u)$  et  $\tau(u)$ ; leur utilisation dans l'étude asymptotique de cette suite n'est donc pas une incohérence.

Nous mettons en place une classification, qui va permettre, dans la majorité des cas, de fournir une minoration d'une suite B-régulière  $(u_n)$  valable pour une infinité de n.

**Définition 46.** Soit  $(u_n)$  une suite B-régulière de rayon spectral  $\rho$ , de multiplicité  $\tau$  et dont  $A_0$ ,  $A_1, \ldots, \lambda, \gamma$  est une représentation linéaire réduite.

- Nous disons que la suite  $(u_n)$  ressortit au cas marginal si elle vérifie les conditions suivantes.
  - 1. Il n'y a qu'une valeur propre  $\mu$  des  $A_r$  qui réalise le rayon spectral ( $|\mu| = \rho$ ) et il n'y a qu'un bloc de Jordan relatif à  $\mu$ , dans les formes normales de Jordan des  $A_r$ , qui a la taille  $\tau$ .
  - 2. Cet unique bloc  $J(\mu, \tau)$  est associé à la matrice  $A_0$ .
  - 3. Le vecteur  $\kappa$  qui engendre le sous-espace associé au bloc  $J(\mu,\tau)$  vérifie

$$\lambda A_{\nu}(A_0 - \mu)^{\tau - 1} \kappa = 0,$$

pour tout mot v qui n'est pas dans  $x_0^*$ .

- La suite  $(u_n)$  appartient au cas hypermarginal si elle réunit les conditions suivantes.
  - 1. Il n'y a qu'une valeur propre,  $\mu$ , qui réalise le rayon spectral et elle est simple.
  - 2. Cette valeur propre n'apparaît que dans le spectre de  $A_0$ .
  - 3. Le vecteur propre  $\kappa$  relatif à  $\mu$  vérifie

$$\lambda A_{v}\kappa = 0.$$

pour tout mot v qui n'est pas dans  $x_0^*$ .

- La suite  $(u_n)$  rentre dans le cas ordinaire si elle n'appartient pas au cas marginal.

EXEMPLE 100 : Considérons le cas des suites nulles à partir d'un certain rang. En terme de série génératrice ordinaire, il s'agit des polynômes. Il est facile de constater qu'un polynôme f(z) de degré d est une série B-régulière de rang au moins  $\lambda(d)+1$  [13, p. 114]. De plus les opérateurs de section d'indice non nul induisent sur le sous-espace stable par section engendré par f(z) des opérateurs nilpotents car  $S_r^{\lambda(d)+1}g(z)=0$  pour

#### CHAPITRE 7. ASYMPTOTIQUE DES SUITES MAHLÉRIENNES

 $r \neq 0$  et g(z) polynôme de degré au plus d. Pour l'opérateur de section  $S_0$ , nous remarquons de la même façon que  $(S_0 - 1)S_0^{\lambda(d)}g(z) = 0$  si g(z) est un polynôme de degré au plus d car  $S_0^{\lambda(d)}g(z)$  est une constante. Ainsi la valeur propre 1 est simple et zéro est valeur propre de multiplicité  $\operatorname{rg}(f) - 1$ .

Le rayon spectral est donc 1 et la multiplicité  $\tau$  vaut 1, puisque la valeur propre 1 est simple. Si nous utilisons une représentation linéaire réduite  $A_0, A_1, \ldots, \lambda, \gamma$ , la série f(z) correspond au vecteur colonne  $\gamma$  et la série 1 correspond à une constante près au vecteur colonne  $\kappa = A_0^{\lambda(d)} \gamma$ . Ce  $\kappa$  est donc un vecteur propre de  $A_0$  relatif à la valeur propre 1. Cependant toute application d'un opérateur de section  $S_r$  avec r non nul annule la série 1, ce qui fait que  $A_v \kappa = 0$  et a fortiori  $\lambda A_v \kappa = 0$  pour tout mot v qui n'est pas dans  $x_0^*$ . Ainsi les suites nulles à partir d'un certain rang entrent dans le cas hypermarginal.

La terminologie que nous employons exprime l'espoir que le cas marginal n'est pas fréquent et que le cas hypermarginal se réduit quasiment aux suites nulles à partir d'un certain rang. Rien n'est moins sûr, et il serait peut être utile de tenir compte du second module des valeurs propres. Cependant la difficulté qu'il y a de construire une représentation réduite satisfaisant toutes les contraintes du cas marginal ou du cas hypermarginal nous fait espérer que la nature, qui sait rester simple dans sa splendeur, ne nous poussera pas dans cette nécessité. D'autre part la recherche du cas dans lequel entre une suite B-régulière donnée est aisée en pratique.

EXEMPLE 101 : Considérons la suite 2-régulière  $(u_n)$  définie par la représentation réduite standard

$$A_0 = \begin{pmatrix} 1 & 0 & 0 & 0 \\ 0 & 1 & 0 & 0 \\ 0 & 0 & 2 & 0 \\ 0 & 0 & 0 & 1 \end{pmatrix}, \quad A_1 = \begin{pmatrix} 1 & 0 & 1 & 0 \\ 2 & 1 & 0 & 0 \\ -1 & 0 & 0 & 0 \\ -1 & 0 & 0 & 0 \end{pmatrix},$$

$$\lambda = \begin{pmatrix} 0 & 1 & 0 & 1 \end{pmatrix}, \quad \gamma = \begin{pmatrix} 1 \\ 0 \\ 0 \\ 0 \end{pmatrix}.$$

Les valeurs propres de  $A_0$  sont 1 et 2 et celles de  $A_1$  sont 0, 1, -j et  $-j^2$ . Le module maximum correspond donc à la valeur propre 2 de  $A_0$ , qui est simple. Nous avons donc  $\rho=2$  et  $\tau=1$ . Le vecteur  $\kappa$ , vecteur propre de  $A_0$  relatif à la valeur propre 2, est le troisième vecteur de base. Dans ce cas particulier, si la suite est marginale, elle est hypermarginale. La troisième condition de la définition signifie alors que  $A_0$ ,  $A_1$ ,  $\lambda$ ,  $\kappa$  est une représentation linéaire de la série 1, c'est-à-dire de la suite 1, 0, 0, 0, etc. Comme celle-ci est de rang 1, il suffit de calculer les termes de la suite définie par  $A_0$ ,  $A_1$ ,  $\lambda$ ,  $\kappa$  jusqu'au rang 31, d'après le théorème d'égalité (cf. page 88). Or les premières valeurs sont

$$0, 0, 0, 1, 0, 1, 2, 3, 0, 1, \dots$$

et la suite ressortit donc au cas ordinaire. Comme nous allons le voir, ceci implique que  $u_n$  a un comportement en n pour une infinité d'entiers n (cf. figure 7.2).

**Proposition 56.** Soit  $(u_n)$  une suite B-régulière de rayon spectral  $\rho$  et d'ordre de multiplicité  $\tau$ . Si la suite est de type ordinaire, il existe une infinité d'entiers n et une constante non nulle, C, telles que

$$|u_n| \ge C \rho^{\lambda(n)} \lambda(n)^{\tau-1}$$
.

Si la suite n'est pas de type hypermarginale, il existe une infinité d'entiers n et une constante non nulle, C, telles que

$$|u_n| \ge C \rho^{\lambda(n)}$$
.

La démonstration est un peu technique et nous allons commencer par un exemple.

<span id="page-164-0"></span>Figure 7.2

La suite d´efinie par la repr´esentation lin´eaire r´eduite

$$A_{0} = \begin{pmatrix} 1 & 0 & 0 & 0 \\ 0 & 1 & 0 & 0 \\ 0 & 0 & 2 & 0 \\ 0 & 0 & 0 & 1 \end{pmatrix}, \quad A_{1} = \begin{pmatrix} 1 & 0 & 1 & 0 \\ 2 & 1 & 0 & 0 \\ -1 & 0 & 0 & 0 \\ -1 & 0 & 0 & 0 \end{pmatrix},$$

$$\lambda = \begin{pmatrix} 0 & 1 & 0 & 1 \end{pmatrix}, \quad \gamma = \begin{pmatrix} 1 \\ 0 \\ 0 \\ 0 \end{pmatrix}$$

est de type ordinaire. Elle n'a qu'une valeur propre dominante, 2, qui est simple. Nous attendons donc un comportement en 2λ(n)λ(n) <sup>0</sup> n pour une infinit´e d'entiers. Ce comportement apparaˆıt par exemple pour les entiers 7.2 ` + 1, d'´ecriture binaire 130 `1, comme on le constate sur le dessin.

Exemple 102 : Nous avons donn´e page une repr´esentation lin´eaire r´eduite de la suite (Tn) li´ee au tri fusion. En conservant les mˆemes notations, nous pouvons utiliser A<sup>0</sup> ou bien A<sup>1</sup> pour notre propos, car ces deux matrices ont un bloc de Jordan de taille 2 relatif `a la valeur propre 2. Nous choisissons arbitrairement A0. La matrice de passage P tel que P <sup>−</sup>1J0P = A<sup>0</sup> est

$$P = \left( \begin{array}{ccccc} 1/2 & 1/2 & -2/25 & 1/2 & -1/2 \\ 0 & 0 & 1/2 & 0 & 1 \\ -4/25 & -3/25 & -3/25 & 4/25 & 4/25 \\ 1/5 & 2/5 & 2/5 & 4/5 & 4/5 \\ 0 & 0 & 1 & 0 & 0 \end{array} \right).$$

La matrice J ` <sup>0</sup> vaut

$$J_0^\ell = \left( \begin{array}{ccccc} 1 & \ell & 0 & 0 & 0 \\ 0 & 1 & 0 & 0 & 0 \\ 0 & 0 & 2^\ell & 2^{\ell-1}\ell & 0 \\ 0 & 0 & 0 & 2^\ell & 0 \\ 0 & 0 & 0 & 0 & 1 \end{array} \right)$$

#### CHAPITRE 7. ASYMPTOTIQUE DES SUITES MAHLÉRIENNES

et la matrice  $A_0^{\ell} = P^{-1}J_0^{\ell}P$  est donc

$$\left( \begin{array}{cccccccccccccccccccccccccccccccccccc$$

Cette dernière matrice comporte des termes en  $2^{\ell-1}\ell$ . Choisissons arbitrairement une colonne qui comporte de tels termes, par exemple la troisième. Cette troisième colonne s'extrait en multipliant à droite par le troisième vecteur de base, qui est  $A_1A_0\gamma$ ,

$$A_0^{\ell} A_1 A_0 \gamma = \begin{pmatrix} 4 + 4\ell - 42^{\ell} + 42^{\ell-1}\ell \\ -5 - 4\ell + 52^{\ell} - 62^{\ell-1}\ell \\ 1 \\ 1 + \ell - 2^{\ell} + 22^{\ell-1}\ell \\ 0 \end{pmatrix}.$$

Les coefficients de  $2^{\ell-1}\ell$  dans ce dernier vecteur fournissent le vecteur

$$\begin{pmatrix} 4 \\ -6 \\ 0 \\ 2 \\ 0 \end{pmatrix}$$

qui est proportionnel à la troisième colonne de la matrice

$$P^{-1} = \begin{pmatrix} 8 & 8 & 10 & -7 & 16/25 \\ -8 & -8 & -15 & 8 & -41/25 \\ 0 & 0 & 0 & 0 & 1 \\ 2 & 1 & 5 & -1 & 33/50 \\ 0 & 1 & 0 & 0 & -1/2 \end{pmatrix}.$$

D'ailleurs ceci est vrai quel que soit la colonne choisie, parce qu'il n'y a qu'un bloc de Jordan de taille 2 relatif à la valeur propre 2. Ce vecteur n'est rien d'autre que  $(A_0 - 2)\kappa$  en appelant  $\kappa$  le quatrième vecteur colonne de  $P^{-1}$ , qui engendre le sous-espace relatif à ce bloc de taille 2. La forme linéaire de vecteur ligne

$$\lambda A_1 = (0 \ 1 \ 3 \ 5 \ 11)$$

ne s'annule pas sur ce vecteur des coefficients de  $2^{\ell-1}\ell$ , ce qui implique que cette suite ressortit au cas ordinaire. Nous obtenons ainsi

$$\lambda A_1 A_0^{\ell} A_1 A_0 \gamma = 3 + \ell + 4 2^{\ell - 1} \ell$$

et le coefficient de  $2^{\ell-1}\ell$  n'est pas nul. Ceci montre que

$$T_{2^{\ell+2}+2} \sim_{\ell \to +\infty} 4 \, 2^{\ell-1} \ell.$$

Passons maintenant au cas général.

DÉMONSTRATION. Nous choisissons une représentation linéaire réduite, standard et typique, comme au chapitre 4 section 4.4. La dimension de cette représentation linéaire  $A_0, A_1, \ldots, \lambda, \gamma$  est N et  $A_w$  désigne le produit  $A_{w_\ell} \cdots A_{w_1}$  si w est le mot  $w_\ell \cdots w_1$ .

Le point crucial est que l'ensemble des  $A_w\gamma$  avec  $w \in \mathcal{X}^*$  engendre  $\mathbb{C}^{N\times 1}$  et l'ensemble des  $\lambda A_w$  avec  $w \in \mathcal{X}^*$  engendre  $\mathbb{C}^{1\times N}$  parce que la représentation est réduite [13, p. 37]. Plus précisément le ressort de la démonstration est la proposition 28 de la page 88.

Commençons par une version approximative, que nous critiquerons ensuite. Parmi les matrices  $A_0, A_1, \ldots$ , il est possible de choisir une matrice, disons A, qui donne un bloc de Jordan relatif à une valeur propre  $\mu$  de module  $\rho$  de taille maximale  $\tau$ . Ce bloc correspond à un sous-espace de  $\mathbb{C}^N$  engendré par un certain vecteur  $\kappa$  et une base de ce sous-espace est constituée de  $\kappa$ ,  $(A - \mu)\kappa, \ldots, (A - \mu)^{\tau-1}\kappa$ . Pour  $\ell$  plus grand que  $\tau$ , les matrices  $A^{\ell}$  comportent des coefficients en  $\mu^{\ell}\ell^{\tau-1}$ . Si de tels coefficients apparaissent dans la colonne j, nous utilisons un mot w tel que  $A_w\gamma$  soit le j-ième vecteur de base  $\mathbb{C}^{N\times 1}$ . La multiplication de la matrice  $A^{\ell}$  à droite par le j-ième vecteur de base, qui est  $A_w\gamma$ , fournit un vecteur de  $\mathbb{C}^{N\times 1}$ , dont certains coefficients sont en  $\mu^{\ell}\ell^{\tau-1}$ . Le vecteur des coefficients de ce  $\mu^{\ell}\ell^{\tau-1}$  est  $(A-\mu)^{\tau-1}\kappa$  et son orthogonal est un hyperplan de  $\mathbb{C}^{1\times N}$ . Nous pouvons trouver un mot v tel que  $\lambda A_v(A-\mu)^{\tau-1}\kappa$  ne soit pas nul, parce que les  $\lambda A_w$  engendrent l'espace  $\mathbb{C}^{1\times N}$  et ne sont donc pas tous dans un hyperplan. Le produit  $\lambda A_vA^{\ell}A_w\gamma$  est la valeur de la suite sur un entier  $n=B^{\ell}n_0+t$  si  $n_0$  est la valeur du mot v et t est la valeur du mot w. Cette valeur s'exprime par une combinaison linéaire des coefficients de  $A^{\ell}$  qui comporte effectivement un terme en  $\mu^{\ell}\ell^{\tau-1}$  et en faisant varier  $\ell$ , nous obtenons bien une infinité d'entiers n pour lesquels  $u_n$  vérifie une inégalité

$$|u_n| \ge C \rho^{\lambda(n)} \lambda(n)^{\tau - 1}.$$

A dire vrai, il y a quelques points douteux dans ces affirmations. D'abord il se pourrait que le mot v commence par des 0 et ne fournisse pas une écriture d'entier. Ceci est un faux problème parce que la représentation est standard et la relation  $\lambda A_0 = \lambda$  permet d'éliminer les zéros de tête.

Ensuite il se pourrait que le seul mot v, ne commençant pas par des zéros et tel que  $\lambda A_v (A-\mu)^{\tau-1}\kappa$  ne soit pas nul, ce mot donc soit le mot vide. Si la suite est de type ordinaire, un terme en  $\mu^\ell \ell^{\tau-1}$  est tout de même garanti. En effet ou bien nous utilisons un bloc de Jordan d'une matrice  $A_r$  qui n'est pas  $A_0$  et même si v est le mot vide nous avons une écriture d'entier; ou bien nous sommes obligés de prendre la matrice  $A_0$  mais il y a plusieurs blocs de Jordan adéquats, les deux vecteurs  $(A-\mu)^{\tau-1}\kappa$  sont indépendants, leur orthogonal est de dimension N-2 et il est impossible que seul parmi les  $\lambda A_v$  le vecteur ligne  $\lambda$  ne soit pas dans cet orthogonal; ou bien nous devons prendre la matrice  $A_0$ , elle n'a qu'un bloc de Jordan adéquat, mais il existe un mot v qui comporte des chiffres non nuls tel que  $\lambda A_v (A-\mu)^{\tau-1}\kappa$  ne soit pas nul.

Si la suite est dans le cas marginal sans être dans le cas hypermarginal, il est encore possible de garantir un terme en  $\mu^{\ell}$ . Si le bloc de Jordan relatif à  $\mu$  a une taille  $\tau$  qui vaut au moins deux, nous utilisons  $(A-\mu)^{\tau-2}\kappa$  au lieu de  $(A-\mu)^{\tau-1}\kappa$  et comme ces deux vecteurs sont indépendants, nous sommes certains de trouver un mot v, qui n'est pas dans  $0^*$ , pour lequel  $\lambda A_v (A-\mu)^{\tau-2}\kappa$  n'est pas nul, ce qui donne un terme en  $\mu^{\ell}\ell^{\tau-2}$ . Si la valeur propre  $\mu$  est simple, il est possible de trouver, d'après le point  $\beta$ . de la définition du cas marginal, un mot v, qui à nouveau n'est pas dans  $0^*$ , et pour lequel  $\lambda A_v \kappa$  n'est pas nul d'où un terme en  $\mu^{\ell}$ .

Enfin, si la forme normale de Jordan de la matrice A ne comporte qu'un bloc de taille  $\tau$  relatif aux valeurs propres de module  $\rho$  ou s'il y en a plusieurs mais tous relatifs à la même valeur propre  $\mu$  de module  $\rho$ , la conclusion est atteinte, car nous avons, pour le cas ordinaire, une égalité asymptotique de la forme

$$u_n \sim C\mu^\ell \ell^{\tau-1}$$

pour tous les  $n = B^{\ell}n_0 + t$ . Il faut préciser que la constante C qui apparaît dans cette égalité asymptotique est non nulle parce que, même s'il y a plusieurs valeurs propres à considérer, les vecteurs propres utiles sont indépendants, ce qui empêche les phénomènes d'annulation. Cependant il se pourrait qu'à la matrice A correspondent plusieurs blocs de taille  $\tau$  relatifs à différentes valeurs propres  $\mu_1, \ldots, \mu_m$  de module  $\rho$ . Dans ce cas le raisonnement donne seulement, dans le cas ordinaire,

$$u_n = C_1 \mu_1^{\ell} \ell^{\tau - 1} + \dots + C_m \mu_m^{\ell} \ell^{\tau - 1} + o(\rho^{\ell} \ell^{\tau - 1}),$$

avec des  $C_k$  non nuls. En simplifiant par  $\rho^{\ell}\ell^{\tau-1}$  et en mettant en valeur les arguments, qui sont distincts deux à deux modulo  $2\pi$ , nous sommes ramenés à prouver qu'il existe une constante C tels que

$$\left| C_1 e^{i\ell\alpha_1} + \dots + C_m e^{i\ell\alpha_m} \right| \ge C$$

pour une infinité de  $\ell$ . Le cas marginal non hypermarginal amène la même remarque et le petit lemme technique qui suit permet de conclure, pour le cas ordinaire comme pour le cas marginal non hypermarginal.

#### CHAPITRE 7. ASYMPTOTIQUE DES SUITES MAHLÉRIENNES

En effet ce lemme montre que la somme

$$C_1e^{i\ell\alpha_1} + \dots + C_me^{i\ell\alpha_m}$$

tend en moyenne de Cesàro vers la somme des  $|C_k|^2$  et ne tend donc pas vers 0, ce qui est exactement la propriété demandée.

**Lemme 10.** Soient  $C_1, \ldots, C_m$  des nombres complexes non nuls et  $\alpha_1, \ldots, \alpha_m$  des réels non congrus modulo  $2\pi$ . Le polynôme trigométrique

$$f(t) = C_1 e^{i\alpha_1 t} + \dots + C_m e^{i\alpha_m t}$$

vérifie

$$\lim_{N \to +\infty} \frac{1}{N} \sum_{n=0}^{N-1} |f(n)|^2 = \lim_{T \to +\infty} \frac{1}{T} \int_0^T |f(t)|^2 dt = \sum_{k=1}^m |C_k|^2.$$

DÉMONSTRATION. Le module au carré de f(n) vaut

$$|f(n)|^2 = \sum_k |C_k|^2 + \sum_{k \neq \ell} C_k \overline{C_\ell} e^{in(\alpha_k - \alpha_\ell)}.$$

Par hypothèse aucune des différences  $\alpha_k - \alpha_\ell$  n'est congrue à 0 modulo  $2\pi$  et il en résulte que les sommes

$$\sum_{n=0}^{N-1} e^{in(\alpha_k - \alpha_\ell)}$$

restent des O(1) quand N tend vers l'infini. Ainsi

$$\frac{1}{N} \sum_{n=0}^{N-1} |f(n)|^2$$

tend vers la somme des  $|C_k|^2$ , qui est la moyenne quadratique de f(t).

En fait, tout nous pousse à croire que  $\rho^{\lambda(n)}\lambda^{\tau-1}(n)$ , ou si l'on préfère  $n^{\log_B \rho} \log_B^{\tau-1} n$ , est le bon ordre de grandeur de la suite  $(u_n)$ , disons génériquement. Ceci signifie que la suite a un équivalent asymptotique

$$u_n \sim n^{\log_B \rho} \log_B^{\tau - 1} n \ F(\log_B n),$$

avec une fonction F qui est 1-périodique à cause des relations de récurrence vérifiées par la suite  $(u_n)$ . Bien entendu ce résultat est encore hors d'atteinte, mais tous les exemples issus de la nature corroborent ce sentiment.

EXEMPLE 103: Le nombre de coefficients binomiaux impairs dans les n premières lignes du triangle de Pascal vaut [66]

$$u_n = \sum_{0 \le k < n} 2^{\nu(k)}.$$

La suite  $(u_n)$  est 2-régulière de rang 2 et admet la représentation réduite

$$A_0 = \begin{pmatrix} 3 & 6 \\ 0 & 1 \end{pmatrix}, \quad A_1 = \begin{pmatrix} 0 & -6 \\ 1 & 5 \end{pmatrix},$$
$$\lambda = \begin{pmatrix} 0 & 1 \end{pmatrix}, \quad \gamma = \begin{pmatrix} 1 \\ 0 \end{pmatrix}.$$

La matrice  $A_0$  a évidemment comme valeur propre 3 et 1 et  $A_1$  a pour valeur propre 2 et 3, ce qui fait que  $\rho(u) = 3$ . De plus les deux matrices sont diagonalisables et  $\tau = 1$ . Nous attendons donc un comportement en  $n^{\lg 3}$ . Effectivement Stolarsky a montré que

$$\frac{1}{3} n^{\lg 3} < u_n < 3 n^{\lg 3}$$

et Flajolet et alii ont précisé ce résultat [34].

Exemple 104 : Nous avons déjà donné (cf. page 110) une représentation réduite de la suite 2-régulière  $(u_n)$ qui à un entier n associe le nombre de facteurs de longueur n du mot de Thue-Morse. Les réduites de Jordan associées sont

$$J_0 = \left(\begin{array}{cccc} 0 & 0 & 0 & 0 & 0 \\ 0 & 1 & 0 & 0 & 0 \\ 0 & 0 & 2 & 0 & 0 \\ 0 & 0 & 0 & 1 & 0 \\ 0 & 0 & 0 & 0 & 1 \end{array}\right), \quad J_1 = \left(\begin{array}{ccccc} 1 & 0 & 0 & 0 & 0 \\ 0 & 2 & 0 & 0 & 0 \\ 0 & 0 & 0 & 1 & 0 \\ 0 & 0 & 0 & 0 & 1 \\ 0 & 0 & 0 & 0 & 0 \end{array}\right)$$

et le rayon spectral vaut donc  $\rho=2$  avec  $\tau=1$ . Nous attendons un comportement en n. De Luca et Varricchio [25, p. 341] ont montré que

$$3n \le u_n \le \frac{10}{3}n.$$

**Théorème 32.** L'abscisse de convergence absolue  $\sigma_a$  de la série de Dirichlet associée à une suite B-régulière de rayon spectral  $\rho(u)$ , qui n'est pas hypermarginale, vérifie

$$0 \le \log_B \rho(u) \le \sigma_a \le 1 + \log_B \rho_+(u).$$

DÉMONSTRATION. L'inégalité  $|u_n| \leq C \rho_+(u)^{\lambda(n)}$  donne, pour s de partie réel  $\sigma$ ,

$$\left| \frac{u_n}{n^s} \right| \le C \frac{n^{\log_B \rho_+(u)}}{n^{\sigma}}$$

et la série de Dirichlet converge absolument si  $\sigma > 1 + \log_B \rho_+(u)$ . Nous avons ainsi  $\sigma_a \le 1 + \log_B \rho_+(u)$ . Inversement, si la suite n'est pas hypermarginale, la minoration  $|u_n| \ge C \rho(u)^{\lambda(n)}$ , valable pour une infinité d'entiers, donne une inégalité

$$\left| \frac{u_n}{n^s} \right| \ge C' \frac{n^{\log_B \rho(u)}}{n^{\sigma}}$$

et il ne peut y avoir convergence que si ce dernier terme a pour limite 0, ce qui impose  $\sigma > \log_{R} \rho(u)$  et fournit  $\sigma_a \geq \log_B \rho(u)$ .

La minoration par 0, vient du fait que 1 est toujours valeur propre de la matrice  $A_0$ , avec les notations usuelles, ce qui garantit l'inégalité  $\rho(u) \geq 1$ .

EXEMPLE 105 : Si  $(u_n)$  est B-régulière, il en est de même de la suite  $(\alpha^{\lambda(n)}u_n)$ . On peut ainsi décaler l'abscisse de convergence de la série de Dirichlet associée de  $\log_R |\alpha|$ .

La fonction  $\zeta$  de Riemann correspond à la suite de rang 2 définie par la représentation

$$A_0 = \begin{pmatrix} 1 & 0 \\ 0 & 1 \end{pmatrix}, \quad A_1 = \begin{pmatrix} 1 & 0 \\ 1 & 0 \end{pmatrix},$$

$$\lambda = \begin{pmatrix} 0 & 1 \end{pmatrix}, \quad \gamma = \begin{pmatrix} 1 \\ 0 \end{pmatrix}.$$

Nous avons  $\rho = 1$ ,  $\tau = 1$  et le cas est ordinaire. L'abscisse de convergence absolue est  $\sigma_a = 1$ , c'est-à-dire la borne supérieure dans l'encadrement précédent.

#### CHAPITRE 7. ASYMPTOTIQUE DES SUITES MAHLERIENNES ´

Dans l'autre sens, la suite caract´eristique des puissances de 2 est de rang 2, admet la repr´esentation

$$A_0 = \begin{pmatrix} 1 & 0 \\ 0 & 1 \end{pmatrix}, \quad A_1 = \begin{pmatrix} 0 & 0 \\ 1 & 0 \end{pmatrix},$$
$$\lambda = \begin{pmatrix} 0 & 1 \end{pmatrix}, \quad \gamma = \begin{pmatrix} 1 \\ 0 \end{pmatrix},$$

et fournit la s´erie

$$\sum_{k \ge 0} \frac{1}{2^{ks}}.$$

Ici encore le cas est ordinaire, ρ = 1, τ = 1 et l'abscisse de convergence absolue, σ<sup>a</sup> = 0, est la borne inf´erieure de l'encadrement pr´ec´edent.

#### <span id="page-169-0"></span>7.2.2 Demi-r´eseaux

L'apparition d'une fonction p´eriodique est usuelle dans l'´etude du comportement des suites Br´eguli`eres. Cela tient `a la disposition r´eguli`ere des singularit´es dans l'int´egrande de la formule de Perron, comme le montre le r´esultat suivant qui est bien connu des r´egularistes patent´es [\[5\]](#page-228-19) mais ne semble pas avoir ´et´e ´enonc´e dans toute sa g´en´eralit´e jusqu'ici. Remarquons que l'ordre d'un pˆole χ est major´e par k s'il est de multiplicit´e 0, 1, . . . ou k. Si l'ordre est 0, alors χ n'est pas pˆole.

Th´eor`eme 33 (Th´eor`eme des demi-r´eseaux). Soit u(s) la s´erie de Dirichlet associ´ee `a une suite B-r´eguli`ere, dont une repr´esentation lin´eaire r´eduite est A0, A1, . . . Cette s´erie se prolonge en une fonction m´eromorphe dans le plan complexe. Les pˆoles de ce prolongement sont dans les demir´eseaux gauches obtenus en translatant d'un entier n´egatif les logarithmes en base B des valeurs propres non nulles de la matrice Q = A<sup>0</sup> + A<sup>1</sup> + · · · . De plus les ordres des pˆoles sont major´es par les ordres de multiplicit´e des valeurs propres correspondantes comme racines du polynˆome caract´eristique de Q.

L'apparition de la matrice Q n'est pas nouvelle. Nous avons consid´er´e, page , la condens´ee d'une s´erie B-r´eguli`ere f(z),

$$Kf(t) = \sum_{\ell \ge 1} \left( \sum_{B^{\ell-1} \le n < B^{\ell}} f_n \right) t^{\ell}.$$

En explicitant les termes de la suite (fn) en fonction d'une repr´esentation lin´eaire A0, A1, . . . , la condens´ee s'exprime sous la forme

$$Kf(t) = \sum_{\ell \geq 1} \sum_{\epsilon_0, \dots, \epsilon_{\ell-1}} \lambda A_{\epsilon_{\ell-1}} \cdots A_{\epsilon_1} \gamma t^{\ell}$$

$$= t \lambda \sum_{\ell \geq 1} (t [A_0 + \dots + A_{B-1}])^{\ell-1} \gamma$$

$$= t \lambda [I_N - t Q]^{-1} \gamma$$

$$= \frac{t}{\chi_Q(t)} \lambda C(t) \gamma ,$$

si C(t) est la comatrice de I − tQ et χQ(t) le polynˆome caract´eristique de Q. Ainsi les pˆoles de la s´erie de Dirichlet sont parmi les logarithmes des pˆoles de la s´erie condens´ee et leurs d´ecal´es vers la gauche.

DÉMONSTRATION. Dans l'espace vectoriel stable par section défini par la suite, nous considérons une base constituée de sous-suites de la suite  $(u_n)$ , plus précisément de sections de la suite, comme indiqué dans le théorème des récurrences typiques page 86. Sans perte de généralité,  $(u_n)$  est le premier élément de la base. Les matrices  $A_0, A_1, \ldots$  sont les matrices des opérateurs de section dans cette base.

Introduisons ensuite les séries de Dirichlet  $u_1(s), \ldots, u_N(s)$  associées aux différentes suites qui constituent la base. En particulier  $u_1(s)$  est la série associée à la suite  $(u_n)$ . L'utilisation de sous-suites garantit que toutes ces séries ont une abscisse de convergence absolue inférieure à  $\sigma_a$ , l'abscisse de convergence absolue de  $u_1(s)$ . Nous pouvons donc considérer le vecteur ligne de série de Dirichlet

$$U(s) = (u_1(s) \dots u_N(s)),$$

qui est analytique dans le demi-plan droit  $\sigma > \sigma_a$ , en notant  $\sigma$  la partie réelle de s comme il est d'usage.

Chaque série  $u_i(s)$ , composante de U(s), se décompose en B séries de Dirichlet, suivant les résidus modulo B des indices,

$$u_i(s) = \sum_{n>0} \frac{u_{i,n}}{n^s} = \sum \frac{u_{i,Bn}}{(Bn)^s} + \sum \frac{u_{i,Bn+1}}{(Bn+1)^s} + \cdots$$

Le développement des  $1/(1 + r/Bn)^s$  par la formule du binôme donne un développement uniformément convergent en n,

$$\frac{1}{\left(1 + \frac{r}{Bn}\right)^s} = 1 - \frac{rs}{B} \frac{1}{n} + \frac{rs(s+1)}{2B^2} \frac{1}{n^2} + \dots + \frac{(-1)^k r^k}{B^k} \binom{s+k-1}{k} \frac{1}{n^k} + \dots$$

et des séries de la forme

$$\frac{(-1)^k r^k}{B^k} \binom{s+k-1}{k} \sum_n \frac{u_{i,Bn+r}}{n^{s+k}}.$$

Les  $u_{i,Bn+r}$  s'expriment linéairement en les  $u_{j,n}$  grâce aux matrices  $A_r$  et nous obtenons ainsi

$$U(s)(B^s I_N - Q) = B^s \sum_{r=1}^{B-1} \frac{U_r}{r^s} + \sum_{r=1}^{B-1} \sum_{k=1}^{+\infty} (-1)^k \binom{s+k-1}{k} \left(\frac{r}{B}\right)^k U(s+k) A_r,$$

avec  $Q = A_0 + A_1 + \cdots$ . Le second membre de cette égalité converge normalement pour  $\sigma \geq \sigma_a - 1 + \epsilon$ , parce que U(s) a une limite quand  $\sigma$  tend vers  $+\infty$ , et définit donc une fonction, V(s), analytique dans le demi-plan  $\sigma > \sigma_a - 1$ . La multiplication à gauche par la comatrice  $C(B^s)$  de  $B^s I_N - Q$  fournit l'égalité

$$\det(B^s I_N - Q) U(s) = C(B^s) V(s).$$

ce qui montre que U(s) vérifie une équation fonctionnelle infinie. Cette équation permet de prolonger U(s) en une fonction méromorphe dans le plan complexe, par une récurrence qui fait gagner une unité vers la gauche à chaque pas. Les seuls pôles possibles de U(s) sont les s tels que  $B^s$  soit valeur propre de Q et leurs décalés vers la gauche par un entier. Quand aux ordres de multiplicités, il proviennent des ordres de multiplicité de  $B^s$  comme racine du polynôme caractéristique de Q. Il faut toutefois remarquer qu'il peut y avoir des phénomènes de superposition des demi-réseaux.

Enfin les valeurs propres de Q sont indépendantes de la représentation réduite utilisée puisque deux telles représentations sont semblables.

Exemple 106 : Soit  $\omega$  une racine B-ième de l'unité et u(s) la série de Dirichlet

$$u(s) = \sum_{n>1} \frac{\omega^{\nu(n)}}{n^s},$$

où  $\nu(n)$  est la somme des chiffres de n en base B. La suite  $(\omega^{\nu(n)})$  est B-régulière de rang 1 (ou 2 si on annule le terme d'indice 0) avec des matrices  $A_r$  qui se réduisent aux nombres  $\omega^r$ .

#### CHAPITRE 7. ASYMPTOTIQUE DES SUITES MAHLÉRIENNES

Si  $\omega = 1$ , la matrice Q est le nombre B et nous attendons des pôles, au plus simples, en les  $1 + 2ik\pi - \ell$  avec k entier relatif et  $\ell$  entier naturel. Comme u(s) est la fonction  $\zeta$  de Riemann, seul 1 est réellement pôle.

Si  $\omega$  est une racine B-ième de l'unité différente de 1, la matrice Q est le nombre 0 et la fonction u(s) est entière, comme l'indique Allouche et Cohen [5, p. 533].

EXEMPLE 107 : Nous considérons des déplacements sur la demi-droite des entiers naturels. Le point de départ est 0 et le point d'arrivée un entier n. Les déplacements se font par des sauts vers l'avant ou l'arrière et d'amplitude des puissances de 2. L'écriture binaire de n fournit une trajet en  $\nu(n)$  sauts, le nombre de bits de valeur 1 dans n. Cependant nous cherchons le trajet le court, c'est-à-dire avec le nombre minimum de sauts, que nous appelons  $w_n$ . Ainsi pour n=14, l'écriture binaire 14=8+4+2 donne un trajet en 3 sauts, mais avec 14=16-2 nous avons un trajet en  $w_{14}=2$  sauts, ce qui est bien le minimum car 14 n'est pas une puissance de 2.

La suite  $(w_n)$  apparaît dans différents contextes [55, 56]. Elle peut être définie par  $w_0 = 0$ ,  $w_n = 1$  si  $n = 2^k$  et  $w_n = 1 + \min(w_{n-2^k}, w_{2^{k+1}-n})$  si  $2^k < n < 2^{k+1}$ . De plus elle est 2-régulière de rang 4 et une représentation linéaire réduite est donnée par

$$A_0 = \begin{pmatrix} 1 & 0 & 0 & -1 \\ 0 & 0 & 0 & 1 \\ 0 & 1 & 1 & 1 \\ 0 & 0 & 0 & 0 \end{pmatrix}, \quad A_1 = \begin{pmatrix} 0 & 0 & -1 & 0 \\ 1 & 0 & 1 & 0 \\ 0 & 0 & 1 & 0 \\ 0 & 1 & 0 & 1 \end{pmatrix}$$

$$\lambda = \left(\begin{array}{cccc} 0 & 1 & 1 & 2 \end{array}\right), \quad \gamma = \left(\begin{array}{c} 1 \\ 0 \\ 0 \\ 0 \end{array}\right).$$

Au vu de l'inégalité  $1 \le w_n \le \nu(n) \le \lambda(n)$ , valable pour  $n \ge 1$ , il est clair que l'abscisse de convergence absolue de la série de Dirichlet associée

$$w(s) = \sum_{n>1} \frac{w_n}{n^s}$$

vaut 1. D'ailleurs  $\rho(w) = 1$  et  $\tau(w) = 2$ . La matrice

$$Q = A_0 + A_1 = \left(\begin{array}{cccc} 1 & 0 & -1 & -1 \\ 1 & 0 & 1 & 1 \\ 0 & 1 & 2 & 1 \\ 0 & 1 & 0 & 1 \end{array}\right)$$

admet pour valeurs propres -1, 1 et 2, les deux premières étant simples et la seconde double. En prenant les logarithmes et en posant  $\chi = i\pi/\ln 2$  pour simplifier, nous voyons apparaître comme pôles éventuels les  $(2\,k+1)\chi - \ell$ , les  $2\,k\chi - \ell$  et les  $1+2\,k\chi - \ell$  avec k entier relatif et  $\ell$  entier naturel. Les multiplicités sont respectivement 1, 1 et 2. En tenant compte des collisions, il s'avère que w(s) se prolonge en une fonction méromorphe dans le plan complexe dont les pôles sont parmi les  $1+2\,k\chi$ , les  $2\,k\chi - \ell$  et les  $(2\,k+1)\chi - \ell$ , avec des multiplicités majorées respectivement par 2, 3 et 1, et toujours k entier relatif et  $\ell$  entier naturel.

#### <span id="page-171-0"></span>7.3 Cas interne

Après les séries B-régulières, nous entamons l'étude des produits infinis

$$\prod_{k>0} \frac{1}{\phi(z^{B^k})},$$

en commençant par le cas interne. Notre classification est plutôt une idée directrice qu'un plan strict et nous ne limitons pas à des produits infinis pour ce cas.

Supposons que la série f(z) vérifie une équation, à coefficients tous polynomiaux,

$$c_0(z)f(z) + \dots + c_N(z)f(z^{B^N}) = b(z)$$

dans laquelle  $c_0(z)$  a des racines, dont au moins une est de module strictement plus petit que 1. Cette équation apparaît comme un perturbation de l'équation

$$c_0(z)r(z) = b(z)$$

et le comportement des coefficients va être qualitativement du même type que pour la solution rationnelle de celle-ci.

Exemple 108 : La suite  $(u_n)$ , définie par les conditions initiales  $u_0 = 0$ ,  $u_1 = 1$  et la récurrence

$$u_n = u_{n-1} + u_{n-2} + u_{\lceil n/2 \rceil}$$

est une perturbation de la suite de Fibonacci. La série génératrice associée, f(z), vérifie l'équation

$$(1 - z - z^2)f(z) = z + (1 + z)f(z^2)$$

et ceci fournit par itération

$$f(z) = \frac{z}{1 - z - z^2} + \frac{1}{(1 - z - z^2)(1 - z^2 - z^4)} \left[ z^2 (1 + z) + (1 + z)(1 + z^2) g(z) \right]$$

avec

$$g(z) = \frac{z^4}{1 - z^4 - z^8} + \frac{z^8(1 + z^4)}{(1 - z^4 - z^8)(1 - z^8 - z^{16})} + \frac{z^{16}(1 + z^4)(1 + z^8)}{(1 - z^4 - z^8)(1 - z^8 - z^{16})(1 - z^{16} - z^{32})} + \cdots$$

Notons  $\phi = \frac{1+\sqrt{5}}{2}$  le nombre d'or, ce qui fait que les racines de  $1-z-z^2$  sont  $\alpha = 1/\phi$  et  $\beta = -\phi$ . Comme g(z) est analytique dans le disque  $|z| < \alpha^{1/4}$ , la méthode de soustraction des singularités donne le développement

$$u_n = C\phi^n + (c_+ + (-1)^n c_-)\phi^{n/2} + O(\phi^{n/4}).$$

Les quantités C,  $c_+$ ,  $c_-$  s'expriment en fonction de  $\phi$ ,  $g(1/\phi)$ , etc; par exemple

$$C = \frac{2\phi + 1}{\sqrt{5}} + \frac{\phi^4}{2}g(1/\phi)$$

et numériquement

$$C \simeq 2.0996360882$$
.

Qualitativement nous avons un développement asymptotique complet

$$u_n \underset{n \to +\infty}{\approx} \sum_{k=0}^{+\infty} c_k(n) \phi^{n/2^k},$$

où  $(c_k(n))_n$  est une suite qui admet la période  $2^k$ .

EXEMPLE 109 : Nous avons rencontré au chapitre 3 page 45 la notion d'autocorrélation définie par Guibas et Odlizko. La série génératrice du nombre de mots de longueur n dont l'autocorrélation s'écrit  $10 \cdots 0 \gamma$  vérifie l'équation de Mahler

$$z^{c}(1-qz)f(z) + [z^{c} + (1-qz)P_{\gamma}(z)]f(z^{2}) = 2k(\gamma)z^{2c}[z^{c} + (1-qz)P_{\gamma}(z)],$$

#### CHAPITRE 7. ASYMPTOTIQUE DES SUITES MAHLERIENNES ´

dans laquelle k(γ) est le nombre de mots d'autocorr´elation γ et

$$P_{\gamma}(z) = \sum_{0 \le k < c} \gamma_k z^k$$

si γ = γ0γ<sup>1</sup> · · · γc−1. Cette ´equation tombe dans le cas interne car l'unique racine non nulle de z c (1 − qz) est 1/q < 1 et nous attendons un d´eveloppement asymptotique suivant les q n/2 k . Effectivement Guibas et Odlyzko donnent [\[41,](#page-229-6) p. 33] un premier terme en q <sup>n</sup> et affirment que l'on peut poursuivre le d´eveloppement aussi loin que l'on veut. Ils donnent par ailleurs des valeurs num´eriques pour le coefficient de q <sup>n</sup> dans quelques cas.

Cependant les pˆoles qui apparaissent dans le d´eveloppement obtenu par it´eration peuvent ˆetre tout `a fait illusoires et la difficult´e est de savoir s'ils sont effectivement pr´esents. Il faut remarquer d'ailleurs que la consid´eration de la seule ´equation est insuffisante et qu'il est n´ecessaire de pr´eciser par une autre voie la solution que l'on ´etudie.

Exemple 110 : La fraction rationnelle F(z) = 1/(1 − 16z) satisfait l'´equation de Mahler un peu stupide

$$(1-3z)(1-16z)F(z) + z(1-16z)(1-16z^2)F(z^2) - z(1-16z)(1-16z^4)F(z^4) = 1-3z.$$

Les pˆoles sont `a rechercher parmi les racines carr´ees it´er´ees des racines de c0(z) = (1 − 3z)(1 − 16z). Evidemment ±1/4, ±1/2, ±i/2, etc ne sont pas pˆoles comme on s'en aper¸coit rapidement en it´erant :

$$F(z) = \frac{1}{1 - 16z} - \frac{z(1 - 16z^2)}{1 - 3z} \left( \frac{1}{1 - 16z^2} - \frac{z^2(1 - 16z^4)F(z^4)}{1 - 3z^2} + \frac{z^2(1 - 16z^8)F(z^8)}{1 - 3z^2} \right) + \frac{z(1 - 16z^4)}{1 - 3z} \left( \frac{1}{1 - 16z^4} - \frac{z^4(1 - 16z^8)F(z^8)}{1 - 3z^4} + \frac{z^4(1 - 16z^{16})F(z^{16})}{1 - 3z^4} \right).$$

Il n'est pas encore ´evident que 1/3 et ses racines carr´ees it´er´ees ne sont pas pˆoles. En reprenant les id´ees utilis´ees au chapitre 3 dans la recherche des solutions rationnelles, nous consid´erons le coefficient c2(z) = z(1 − 16z)(1 − 16z 4 ) et ceci ´elimine le pˆole 1/3 et ses racines carr´ees successives, car les pˆoles ne peuvent ˆetre que des racines carr´ees it´er´ees des racines de c2(z).

Exemple 111 : Les deux op´erateurs (1−2 z)−(1−2 z 2 )M et (1−3 z)−(1−3 z 2 )M s'annulent respectivement sur les deux fractions 1/(1 − 2 z) et 1/(1 − 3 z). Leur ppcm

$$z(1+z)(1-2z)(1-3z) - (1+z+z^2)(1-2z^2)(1-3z^2)M + (1-2z^4)(1-3z^4)M^2$$

s'annule donc sur les deux. En appliquant les remarques que nous avons faites sur les ´eventuels singularit´es polaires des solutions, nous constatons que les seuls pˆoles possibles sont 1/2 et 1/3, mais seule la consid´eration des conditions initiales dans la r´ecurrence associ´ee permet de trancher et de dire quel pˆole est effectivement pr´esent dans la solution a/(1 − 2 z) + b/(1 − 3 z).

#### <span id="page-173-0"></span>7.4 Cas modulaire

Le cas modulaire porte sur des produits infinis

$$\prod_{k\geq 0} \frac{1}{\phi(z^{B^k})},$$

dans lequel le polynˆome φ(z) n'a comme racine que des nombres de module 1. Cependant nous avons vu au chapitre 6 qu'un tel produit est B-r´egulier, si les racines de φ(z) sont toutes des

<span id="page-174-0"></span>Figure 7.3

Le comportement de la suite des coefficients du produit Y k≥0 1 1 − 6/5 z 2 <sup>k</sup> + z 2.2 k laisse perplexe le petit asymptoticien.

racines de l'unit´e dont l'ordre, au sens de la th´eorie des groupes, n'est pas premier avec B. Nous ´eliminons donc de telles racines et il reste deux types de racines ; d'une part les racines de l'unit´e dont l'ordre est premier avec B, d'autre part les nombres de module 1, qui ne sont pas des racines de l'unit´e. Autrement dit le cas compl´ementaire se scinde en deux sous-cas, disons commensurable et incommensurable par r´ef´erence aux arguments des racines de φ(z).

Un exemple typique du cas commensurable est la fonction g´en´eratrice du nombre de partitions B-aires d'un entier

$$\prod_{k \ge 0} \frac{1}{1 - z^{B^k}} = \sum_{n \ge 0} p_B(n) \, z^n.$$

Elle a d´ej`a donn´e lieu `a de nombreuses publications comme [\[52\]](#page-230-21), dans laquelle Mahler montre, entre autres choses, que

$$p_B(Bn) = \sum_{n \to +\infty} \frac{B^{-\ell(\ell-1)/2} n^{\ell}}{\ell!} e^{O(1)}$$

si ` est l'entier d´efini par

$$B^{\ell-1}\ell \le n < B^{\ell}(\ell+1).$$

En particulier, il en tire l'´equivalent

$$\ln p_B(n) \underset{n \to +\infty}{\sim} \frac{\ln^2 n}{2 \ln B}.$$

De Bruijn est revenu sur cette question dans [\[23\]](#page-229-5) en ´etudiant le O(1) dans le d´eveloppement

$$\ln p_B(Bn) \underset{n \to +\infty}{=} \frac{1}{2 \ln B} \left( \ln \frac{n}{\ln n} \right)^2 + \left( \frac{1}{2} + \frac{1}{\ln B} + \frac{\ln \ln B}{\ln B} \right) \ln n$$
$$- \left( 1 + \frac{\ln \ln B}{\ln B} \right) \ln \ln n + O(1),$$

#### CHAPITRE 7. ASYMPTOTIQUE DES SUITES MAHLERIENNES ´

dˆu `a Mahler. Il a montr´e que ce O(1) s'explicite en

$$F\left(\frac{\ln n - \ln \ln n}{\ln B}\right) + o(1),$$

o`u F est une fonction 1-p´eriodique et mˆeme qu'il s'exprime par un d´eveloppement asymptotique complet. Nous obtiendrons au chapitre 8 un r´esultat de mˆeme nature pour le produit

$$\prod_{k\geq 0} \frac{1}{\Phi_a(z^B)},$$

o`u Φa(z) est le polynˆome cyclotomique d'indice a, dans l'hypoth`ese o`u a est premier avec B. Ceci g´en´eralise l'exemple des partitions B-aires, qui correspond `a a = 1.

Notre traitement du cas incommensurable sera particuli`erement bref et nous ne citerons qu'un exemple. Le nombre (3 + 4i)/5 est de module 1 sans ˆetre une racine de l'unit´e. Son polynˆome minimal, p(z) = 1 − 6/5 z + z 2 , fournit le produit infini

$$\prod_{k \ge 0} \frac{1}{1 - 6/5 z^{2^k} + z^{2 \cdot 2^k}} = 1 + \frac{6}{5} z + \frac{41}{25} z^2 + \frac{96}{125} z^3 + \frac{576}{625} z^4 + \cdots$$

et les coefficients de celui-ci v´erifient la r´ecurrence

$$u_n = \frac{6}{5}u_{n-1} - u_{n-2} + u_{n/2}$$

avec u<sup>0</sup> = 1, u<sup>1</sup> = 6/5. Cependant nous ne savons pas actuellement traiter cet exemple autrement que par une violente majoration en exp(ln<sup>2</sup> n) qui ne semble pas correspondre au bon ordre de grandeur et il n'est ici que pour m´emoire (cf. figure [7.3\)](#page-174-0).

#### <span id="page-175-0"></span>7.5 Cas externe

Il reste enfin le cas d'un produit infini associ´e `a un polynˆome dont toutes les racines ont un module strictement plus grand que 1. Un exemple typique en est

$$\prod_{k \ge 1} \frac{1}{1 - \rho z^{2^k}}$$

avec ρ < 1. Le graphe de la suite (u(n)) des coefficients (cf. figure [7.4,](#page-176-0) o`u ρ = 1/2) fait apparaˆıtre des ph´enom`enes p´eriodiques comme pour les suites B-r´eguli`eres. En particulier il est tentant de comparer les valeurs de la suite pour n et n + 2λ(n)+<sup>k</sup> , o`u, rappelons le, λ(n) est le nombre de bits de n. Le comportement de la suite

$$q_{n,k} = \frac{u(n+2^{\lambda(n)+k})}{u(n)},$$

fait sentir une fonction p´eriodique et surtout est relativement ind´ependant de k. Il semble qu'on passe de la suite (qn,k) `a la suite (qn,`) par une simple transformation affine Ainsi le n-i`eme terme de la suite vaut approximativement une compos´ee de fonctions affines, d´ependant de l'entier n,

$$a_{\ell_1} \circ a_{\ell_2} \circ \cdots \circ a_{\ell_k} \circ F(w(n)),$$

<span id="page-176-0"></span>Figure 7.4 Les coefficients u(n) du produit Y k≥1 1 1 − z 2 k /2 pr´esente un comportement p´eriodique en lgn, assez similaire `a celui des suites 2-r´eguli`eres.

si l'´ecriture binaire de n se d´ecompose en k blocs 10 · · · 0, le i-`eme bloc comportant `<sup>i</sup> z´eros, et w(n) est la suite 2-r´eguli`ere qui donne la longueur du bloc maximal de 1, cˆot´e poids faibles, dans l'´ecriture binaire de n.

Nous ne sommes actuellement pas capable d'expliquer la d´ependance p´eriodique en ln n ; de plus les variations de la fonction ne sont pas assez violentes pour permettre l'utilisation d'une m´ethode de col. Par contre une r´ecurrence ´el´ementaire fournit une majoration qualitative du coefficient d'indice n.

Proposition 57. Les coefficients du d´eveloppement en s´erie d'un produit infini

$$f(z) = \prod_{k \ge 0} \frac{1}{\phi(z^{B^k})},$$

associ´e `a un polynˆome φ(z) dont toutes les racines ont un module strictement plus grand que 1, ont un comportement en n α.

Si φ(z) est de degr´e d est si ses racines ont toutes un module sup´erieur `a 1/ρ, avec ρ < 1, alors

$$f_n \underset{n \to +\infty}{=} O\left(n^{d \log_B(1/(1-\rho))}\right).$$

Demonstration ´ . Il suffit de consid´erer le cas d'une racine et en passant aux modules de consid´erer la suite (vn) d´efinie par v<sup>0</sup> > 0 et

$$v_n = \rho v_{n-1} + v_{n/B}.$$

Une simple r´ecurrence montre que l'on a v<sup>n</sup> ≤ C n<sup>α</sup> d`es que

$$\frac{1}{B^{\alpha}} \le 1 - \rho,$$

d'o`u le r´esultat.

## <span id="page-178-0"></span>Chapitre 8

## Variations cyclotomiques

Le but de ce chapitre est d'illustrer le cas modulaire et sp´ecialement le cas modulaire commensurable d´efini au chapitre 7, en d´eterminant le comportement asymptotique des coefficients du d´eveloppement en s´erie de certains produits infinis. L'exemple basique en est

$$\prod_{k=0}^{+\infty} \frac{1}{1 + z^{2^k} + z^{2^{k+1}}}.$$

Nous consid´ererons plus g´en´eralement le produit infini li´e au polynˆome cyclotomique Φa(z),

$$f_{a,B}(z) = \prod_{k=0}^{+\infty} \frac{1}{\Phi_a(z^{B^k})},$$

dans l'hypoth`ese o`u les entiers a et B sont premiers entre eux. Le cas de base correspond donc `a a = 3 et B = 2. L'´enonc´e vis´e est le th´eor`eme suivant, dont la d´emonstration va s'´etaler sur les sections 2 `a 4. Il donne un d´eveloppement asymptotique du coefficient de z <sup>n</sup> dans fa,B(z), qui met bien en valeur le ph´enom`ene attendu de p´eriodicit´e modulo a, mais aussi une d´ependance p´eriodique plus cach´ee en log n. Nous restons volontairement impr´ecis pour ne pas noyer le r´esultat sous la technique. Les quantit´es utiles seront d´efinies dans la suite.

<span id="page-178-1"></span>Th´eor`eme 34. Soient a et B deux entiers premiers entre eux, le nombre a ´etant libre de carr´e. Le coefficient de z <sup>n</sup> dans le d´eveloppement en s´erie de

$$f_{a,B}(z) = \prod_{k=0}^{+\infty} \frac{1}{\Phi_a(z^{B^k})}$$

admet le d´eveloppement asymptotique complet

$$[z^n] \prod_{k=0}^{+\infty} \frac{1}{\Phi_a(z^{B^k})} \underset{n \to +\infty}{\approx} \exp\left[\frac{\ln^2 \rho}{2 \ln B} + (1+\kappa) \ln \rho + n\rho + \frac{1}{2} \ln n\rho\right] \sum_{k=0}^{+\infty} \frac{1}{(n\rho)^{\frac{k}{2}}} \varpi_k \left(\frac{\ln \rho}{\varphi(a) \ln B}\right),$$

dans lequel les fonctions \$k(v) sont analytiques 1-p´eriodiques et le nombre ρ v´erifie

$$\ln \rho = \lim_{n \to +\infty} -\ln n + \ln \ln n - \ln \ln 2 + o(1).$$

#### CHAPITRE 8. VARIATIONS CYCLOTOMIQUES

Figure 8.1 La suite des coefficients de f3,2(z) pr´esente clairement une p´eriodicit´e modulo 3.

Pr´ecisons un peu les choses. Tout d'abord il n'est pas utile de consid´erer tous les a premiers avec <sup>B</sup>. A l'entier <sup>a</sup> est associ´e son radical <sup>√</sup>a, c'est-`a-dire sa partie libre de carr´e, et les polynˆomes cyclotomiques Φa(z) et Φ√a(z) sont reli´es par (cf. page )

$$\Phi_a(z) = \Phi_{\sqrt{a}}(z^{a/\sqrt{a}}).$$

Il en r´esulte que

$$f_{a,B}(z) = f_{\sqrt{a},B}(z^{a/\sqrt{a}})$$

et il suffit d'´etudier f√a,B(z). Nous supposerons donc d´esormais que a est libre de carr´e, comme dans l'´enonc´e.

Le nombre κ vaut

$$\kappa = -\frac{1}{2} + \frac{\ln a}{\ln B}$$

et ρ est l'unique solution strictement positive de l'´equation

$$\frac{\ln \rho}{\ln B} + n\rho + \kappa = 0.$$

Il satisfait `a l'´egalit´e asymptotique

$$n\rho \ln B = \lim_{n \to +\infty} \ln n - \ln \ln n + O(1)$$

et le coefficient de z <sup>n</sup> dans f(z) se comporte essentiellement comme exp(ln<sup>2</sup> n/2 ln B) puisque ln ρ est de l'ordre de − ln n.

Pour fixer les id´ees nous donnons tout de suite le premier terme du d´eveloppement asymptotique dans le cas a = 3, B = 2.

Exemple 112 : En posant

$$v = \frac{\ln \rho}{2 \ln 2},$$

le coefficient de z <sup>n</sup> dans le produit infini f3,2(z) satisfait `a l'´equivalence

$$[z^n] \prod_{k \ge 0} \frac{1}{1 + z^{2^k} + z^{2 \cdot 2^k}} \underset{n \to +\infty}{\sim}$$

$$\exp\left[2v^2 \ln 2 + v(-2 + \ln 3) - \frac{1}{2}\ln 2n\pi + C + P(v)\right] \times 2\cos\left(\frac{2n\pi}{3} + \frac{\pi}{12} + P^*(v)\right),$$

o`u la constante C est

$$C = -\frac{1}{12 \ln 2} \left( -3 \ln^2 3 + 3 \ln 2 \ln 3 - \ln^2 2 - 6 \ln 2 + 12 \ln 3 + 6 \gamma^2 - \pi^2 + 12 \gamma_1 \right)$$

et les fonctions 1-p´eriodiques P(v) et P ∗ (v) sont d´efinies par leur s´erie de Fourier

$$P(v) = \frac{1}{2 \ln 2} \sum_{k \neq 0} \Gamma(s_k) \zeta(1 + s_k) \left(3^{-s_k} + 1\right) \exp(4ki\pi v),$$

$$P^*(v) = \frac{1}{2 \ln 2} \sum_{k} \Gamma(r_k) 3^{-1/2 - r_k} \left[ \zeta(1 + r_k, 1/3) - \zeta(1 + r_k, 2/3) \right] \exp((4k + 2)i\pi v)$$

avec

$$s_k = 2ik\pi/\ln 2$$
,  $r_k = (2k+1)i\pi/\ln 2$ .

Rappelons que ζ(s, h) est la fonction ζ d'Hurwitz [\[71,](#page-230-22) p. 265] et que γ<sup>1</sup> est la constante d'Euler d'ordre 1 [\[1,](#page-228-20) formule 23.2.5 p. 807],

$$\gamma_1 = \lim_{N \to +\infty} \sum_{k=1}^{N} \frac{\ln k}{k} - \frac{1}{2} \ln^2 N.$$

Il importe de remarquer que les deux fonctions p´eriodiques P(v) et P ∗ (v) ont une amplitude tr`es faible `a cause de la d´ecroissance tr`es violente de la fonction Γ sur l'axe imaginaire d`es que l'on s'´eloigne de 0.

#### <span id="page-180-0"></span>8.1 Synopsis de la preuve

D´esormais nous notons f(z) pour fa,B(z). Le coefficient d'indice n de f(z) est extrait par la formule de Cauchy

$$[z^n]f(z) = \frac{1}{2i\pi} \int_C \frac{f(z)}{z^{n+1}} dz,$$

o`u C est un lacet entourant l'origine. Le lacet utilis´e est un cercle centr´e `a l'origine et coll´e le long du cercle unit´e. Pour ´evaluer cette int´egrale, nous appliquons la m´ethode du col, ce qui est justifi´e par les variations assez violentes de la fonction f au voisinage du cercle unit´e. On peut le constater sur la figure [8.2,](#page-181-0) o`u nous avons repr´esent´e en ´echelle logarithmique les variations du module de f3,2(z) sur le contour d'int´egration que nous utiliserons. Bien que le cercle unit´e soit fronti`ere naturelle, il est clair que certains points ont une importance pr´epond´erante. D'abord les points j et j <sup>2</sup> dominent tous les autres et ceci est naturel car ils sont racines de tous les Φ3(z 2 k ). Ensuite viennent −j et −j 2 , qui sont racines de Φ3(z 2 k ) `a partir de k = 1, puis leur racines carr´ees qui sont racines de Φ3(z 2 k ) `a partir de k = 2, etc. Plus nous it´erons l'extraction des racines carr´ees et moins les points ont de poids dans l'int´egrale.

FIGURE 8.2 Le comportement de  $\ln |f_{3,2}(z)|$  sur le contour d'intégration montre une prédominance des racines cubiques primitives de l'unité et de leurs racines carrées itérées.

Pour mettre en évidence ce comportement de f(z), nous procédons dans un premier temps à une étude locale au voisinage de certaines racines de l'unité,  $\omega$ , en utilisant la transformation de Mellin et le calcul des résidus. L'expression usuelle des polynômes cyclotomiques à l'aide de la fonction de Möbius  $\mu(n)$ ,

<span id="page-181-0"></span>
$$\Phi_a(z) = \prod_{d|a} \left(1 - z^d\right)^{\mu(a/d)},$$

amène à considérer d'abord la série génératrice des partitions B-aires,

$$f_{1,B}(z) = \prod_{k>0} \frac{1}{1 - z^{B^k}}.$$

L'étude locale de  $f_{1,B}(z)$  au voisinage de  $\omega$  passe par la fonction

$$\Lambda_{\omega}(t) = \ln f_{1,B}(\omega e^{-t}) = \sum_{k=0}^{+\infty} \ln \left(1 - \omega^{B^k} e^{-B^k t}\right)^{-1}.$$

La transformée de Mellin de cette dernière fonction est

$$\Lambda_{\omega}^*(s) = \Gamma(s) \sum_{k=0}^{+\infty} B^{-ks} \sum_{n=1}^{+\infty} \frac{\omega^{B^k n}}{n^{s+1}}.$$

Si  $\omega$  est une racine  $aB^{\ell}$ -ième de l'unité, la suite des  $\omega^{B^k}$  est périodique à partir d'un certain rang, ce qui permet d'étudier les singularités de  $\Lambda_{\omega}^*(s)$ . En particulier 0 est pôle d'ordre 2 ou 3 de  $t^{-s}\Lambda_{\omega}^*(s)$ . Plus précisément il est pôle d'ordre 3 si et seulement si  $\omega^{B^{\ell}}$  vaut 1 et le résidu en 0 est alors

$$R\acute{e}s[t^{-s}\Lambda_{\omega}^{*}(s), s = 0] = \frac{\ln^{2} t}{2 \ln B} + \left(\ell - \frac{1}{2}\right) \ln t + \frac{\ln B}{12} + \ell(\ell - 1) \frac{\ln B}{2} - \frac{\gamma^{2} - \frac{\pi^{2}}{6} + 2\gamma_{1}}{2 \ln B} + \sigma_{\omega}(1).$$

La transformation de Mellin inverse donne

$$\Lambda_{\omega}(t) = \frac{1}{2i\pi} \int_{c-i\infty}^{c+i\infty} t^{-s} \Lambda_{\omega}^{*}(s) \, ds$$

et en poussant la droite d'intégration vers la gauche, on montre que  $\Lambda_{\omega}(t)$  est égale à la somme des résidus de  $t^{-s}\Lambda_{\omega}^*(s)$  en ses différents pôles. Il suffit alors de recombiner le résultat obtenu avec la fonction de Möbius pour obtenir un développement local de  $\ln f(\omega e^{-t})$ . Le point remarquable est que  $\ln f(\omega e^{-t})$  a un comportement en  $\ln^2 t$  au voisinage des racines primitives a-ièmes de l'unité et de leurs racines B-ièmes itérées, alors qu'il n'apparaît qu'un  $\ln t$  pour les racines a-ièmes de l'unité non primitives et leurs racines B-ièmes itérées. Cette dichotomie amène à parler de racines majeures et de racines mineures.

Dans un deuxième temps, le cercle d'intégration, qui a pour rayon  $e^{-\rho}$ , est brisé en petits arcs sur lesquels on peut appliquer les développements précédemment obtenus et qui vont donc se classer en arcs majeurs et mineurs. Les petits arcs apparaissent en recouvrant le cercle d'intégration de la formule de Cauchy par de petits onglets dont le demi-angle d'ouverture est  $\theta_0$  et dont les sommets sont les racines  $aB^{\ell}$ -ième de l'unité pour  $\ell$  entre 0 et L avec

$$L = -\frac{\ln \rho}{\ln B} - \frac{\ln a}{\ln B} + \frac{\ln (2\pi \cos \theta_0)}{\ln B} + \delta.$$

La valeur de  $\rho$  est déterminée en appliquant la méthode du col aux arcs majeurs qui font face aux racines primitives a-ième de l'unité, ce qui donne l'équation de col

$$\frac{\ln \rho}{\ln B} + n\rho + \kappa = 0.$$

Cette méthode appliquée aux arcs majeurs et une majoration plus grossière pour les arcs mineurs permet d'évaluer chacune des intégrales sur ces petits arcs et même de donner un développement asymptotique complet pour les premières. Les arcs majeurs fournissent des termes en  $\exp(\ln^2 n)$  et les arcs mineurs apportent des  $\exp(\ln n)$ .

Dans un troisième temps la collecte des différentes contributions montre que seules les racines primitives a-ièmes importent vraiment. Le rapport entre la contribution d'un arc associé à une racine  $aB^{\ell}$ -ième de l'unité et la contribution d'un arc associé à une racine primitive a-ième s'exprime comme l'exponentielle d'un trinôme du second degré en  $\ell$ . Grosso modo ce trinôme est nul en  $\ell=0$ , minimal et négatif en  $\ell=L/2$  et quasi nul en  $\ell=L$ . En ajustant le demi-angle d'ouverture des onglets  $\theta_0$ , on peut diminuer la valeur de L de quelques unités, ce qui garantit que le trinôme reste bien négatif dans tout l'intervalle entre 0 et L et en fait part vers  $-\infty$ . Ainsi la contribution d'une racine  $aB^{\ell}$ -ième de l'unité est-elle négligeable devant celles des racines primitives a-ièmes de l'unité et les contributions de celles-ci donnent la développement asymptotique cherché.

#### <span id="page-182-0"></span>8.2 Etude locale

Le but de cette section est d'étudier le comportement de f(z) au voisinage d'une racine  $aB^{\ell}$ -ième de l'unité. Il y a essentiellement deux comportements locaux.

**Définition 47.** Une racine  $aB^{\ell}$ -ième de l'unité,  $\omega$ , est majeure si  $\alpha = \omega^{B^{\ell}}$  est une racine primitive a-ième de l'unité. Sinon elle est dite mineure.

#### CHAPITRE 8. VARIATIONS CYCLOTOMIQUES

La racine de l'unit´e α est primitive m-i`eme et ω est une racine majeure si m = a et mineure si m est un diviseur strict de a. Remarquons que la racine α d´epend de la valeur de ` utilis´ee, mais son ordre, m, est ind´ependant de `, car a et B sont premiers entre eux. Par exemple ω = exp(2iπ/6) est une racine sixi`eme de l'unit´e, mais aussi une racine douzi`eme ou vingt-quatri`eme ; cependant ω 2 , ω 4 comme ω 8 sont des racines primitives cubiques de l'unit´e. Pour ce qui est de `, nous prendrons toujours la valeur la plus petite possible, de fa¸con qu'il soit bien d´efini.

<span id="page-183-1"></span>Proposition 58. Soit ω une racine aB` -i`eme de l'unit´e et α = ω B` la racine a-i`eme de l'unit´e associ´ee, qui est une racine primitive m-i`eme de l'unit´e. Si ω est majeure la fonction

$$F_{\omega}(t) = \ln f_{a,B}(\omega e^{-t})$$

s'exprime sous la forme

$$F_{\omega}(t) = \frac{\ln^2 t}{2 \ln B} + \left(\ell + \kappa - \frac{\lambda_{\alpha}}{\ln B}\right) \ln t + A_{\omega} + P_{\omega} \left(\frac{\ln t}{\varphi(a) \ln B}\right) + Q_{\omega}(t)$$

et si ω est mineure par

$$F_{\omega}(t) = -\frac{\lambda_{\alpha}}{\ln B} \ln t + A_{\omega} + P_{\omega} \left( \frac{\ln t}{\varphi(m) \ln B} \right) + Q_{\omega}(t).$$

Ces d´eveloppements sont valables pour

$$|t|<\frac{2\pi}{B^{\ell}m},\quad \Re \mathfrak{e}(t)>0.$$

Voyons maintenant comment parvenir `a ce r´esultat qui sera affin´e dans les lemmes [16](#page-195-0) et [17,](#page-197-0) pages et respectivement. Le polynˆome cyclotomique Φa(z) s'´ecrit

$$\Phi_a(z) = \prod_{d|a} (1 - z^d)^{\mu(a/d)} = \prod_{d|a} \Phi_1(z^d)^{\mu(a/d)},$$

o`u µ est la fonction de M¨obius. Nous commen¸cons donc par ´etudier

$$f_{1,B}(z) = \prod_{k=0}^{+\infty} \frac{1}{1 - z^{B^k}}$$

au voisinage d'une racine de l'unit´e, ω, en nous inspirant de De Bruijn [\[23\]](#page-229-5), c'est-`a-dire par la transformation de Mellin. Nous obtenons ainsi un d´eveloppement local de Λω(t) = ln f1,B(ωe−<sup>t</sup> ), puis de Fω(t) = ln fa,B(ωe−<sup>t</sup> ) par combinaison lin´eaire.

#### <span id="page-183-0"></span>8.2.1 Transformation de Mellin

A une racine aB` -i`eme de l'unit´e, ω, est associ´ee une racine a-i`eme de l'unit´e α = ω B` , dont l'ordre est not´e m. Le nombre ω est une racine majeure si m = a et une racine mineure si m est un diviseur strict de a.

Pour ´etudier le comportement de f1,B(z) au voisinage de ω, nous posons z = ωe−<sup>t</sup> , ce qui produit la fonction Λω(t) d´efinie pour Re(t) > 0,

$$\Lambda_{\omega}(t) = \ln f_{1,B}(\omega e^{-t}) = \sum_{k=0}^{+\infty} \ln \left(1 - \omega^{B^k} e^{-B^k t}\right)^{-1}.$$

La transformée de Mellin de cette dernière fonction est

$$\Lambda_{\omega}^*(s) = \Gamma(s) \sum_{k=0}^{+\infty} B^{-ks} \sum_{n=1}^{+\infty} \frac{\omega^{B^k n}}{n^{s+1}}.$$

Elle est clairement définie pour  $\Re \mathfrak{e}(s) > 0$ .

La transformation de Mellin inverse [58, p. 219] fournit, avec c > 0, l'égalité

<span id="page-184-1"></span>
$$\Lambda_{\omega}(t) = \frac{1}{2i\pi} \int_{c-i\infty}^{c+i\infty} t^{-s} \Lambda_{\omega}^{*}(s) \, ds, \tag{8.1}$$

car l'intégrale

$$\int_{c-i\infty}^{c+i\infty} \left| t^{-s} \Gamma(s) \sum_{k=0}^{+\infty} B^{-ks} \sum_{n=1}^{+\infty} \frac{\omega^{B^k n}}{n^{s+1}} \right| ds$$

converge uniformément pour c > 0 et si  $\Re \mathfrak{c}(t) > 0$ 

$$e^{-t} = \frac{1}{2i\pi} \int_{c-i\infty}^{c+i\infty} \Gamma(s) t^{-s} \, ds.$$

Cette expression intégrale de  $\Lambda_{\omega}(t)$  va permettre d'en donner un développement local au voisinage de t=0, par la détermination des singularités de  $\Lambda^*(s)$ . Pour cela il faut d'abord transformer l'écriture de  $\Lambda^*_{\omega}(s)$ . La suite  $\left(\omega^{B^k}\right)$  est périodique à partir du rang  $\ell$  (rappelons que  $\ell$  est toujours pris le plus petit possible) avec une période qui divise  $\varphi(m)$ , l'indicateur d'Euler de m. Ceci introduit une scission de la somme en une partie initiale et une partie finale qui se récrit en tenant compte de la périodicité :

$$\Lambda_{\omega}^{*}(s) = \Gamma(s) \left[ \sum_{k=0}^{\ell-1} B^{-ks} \sum_{n=1}^{+\infty} \frac{\omega^{B^{k}n}}{n^{s+1}} + \sum_{0 \le r < \varphi(m)} \frac{B^{-(r+\ell)s}}{1 - B^{-s\varphi(m)}} \sum_{n=1}^{+\infty} \frac{\omega^{B^{(r+\ell)}n}}{n^{s+1}} \right].$$

La fonction  $\zeta$  d'Hurwitz.

$$\zeta(s,h) = \sum_{n=0}^{+\infty} \frac{1}{(n+h)^s},$$

apparaît alors naturellement comme conséquence de l'égalité

<span id="page-184-0"></span>
$$\sum_{n=1}^{+\infty} \frac{\beta^n}{n^s} = \frac{1}{t^s} \sum_{j=1}^{t} \beta^j \zeta(s, j/t),$$

où  $\beta$  est une racine de l'unité d'ordre t [8, p. 249]. Ceci donne la formule

$$\Lambda_{\omega}^{*}(s) = \frac{\Gamma(s)}{B^{\ell s} m^{s}} \left[ \sigma_{\omega}(s+1) + \frac{1}{m} \frac{1}{1 - B^{-s\varphi(m)}} \sum_{0 \le r < \varphi(m)} B^{-rs} L_{\alpha^{Br}}(s+1) \right], \tag{8.2}$$

si nous posons, pour abréger,

<span id="page-184-2"></span>
$$\sigma_{\omega}(s) = \sum_{0 \le k < \ell} \frac{1}{B^{\ell - k} m} \sum_{j=1}^{B^{\ell - k} a} \omega^{B^k j} \zeta\left(s, \frac{j}{B^{\ell - k} m}\right)$$

$$\tag{8.3}$$

<span id="page-185-1"></span>et

$$L_{\beta}(s) = \sum_{j=1}^{t} \beta^{j} \zeta(s, \frac{j}{t}). \tag{8.4}$$

Dans cette dernière égalité,  $\beta$  est une racine de l'unité primitive d'ordre t, de façon à donner une définition intrinsèque. Il faut noter que  $\sigma_{\omega}(s)$  provient de la partie non périodique de la série de Dirichlet, alors que les  $L_{\alpha^{B^r}}(s)$  proviennent de la partie périodique.

Exemple 113 : Prenons B=2 et  $\ell=0$ , ce qui fait que  $\omega=\alpha$ .

Si  $\alpha = 1$ , nous obtenons

$$\Lambda_1^*(s) = \frac{\Gamma(s)}{1 - 2^{-s}} \zeta(s+1)$$

et, si  $\alpha = j$  ou  $j^2$ ,

$$\Lambda_{\alpha}^{*}(s) = \frac{\Gamma(s)}{1 - 2^{-2s}} \left[ \sum_{n \ge 1} \frac{\alpha^{n}}{n^{s+1}} + 2^{-s} \sum_{n \ge 1} \frac{\alpha^{2n}}{n^{s+1}} \right] = \frac{\Gamma(s)}{1 - 2^{-2s}} \frac{1}{3^{s+1}} \left[ L_{\alpha}(s+1) + \frac{1}{2^{s}} L_{\alpha^{2}}(s+1) \right].$$

Exemple 114 : Avec  $a=1,\,B=2,\,\omega=-1$  et  $\alpha=1,$  le calcul donne

$$\Lambda_{-1}^*(s) = \Gamma(s) \left[ \sum_{n \ge 1} \frac{(-1)^n}{n^{s+1}} + \sum_{k \ge 1} 2^{-ks} \sum_{n \ge 1} \frac{1}{n^{s+1}}, \right]$$

$$\Lambda_{-1}^*(s) = \Gamma(s) \left[ 2^{-s} - 1 + \frac{2^{-s}}{1 - 2^{-s}} \right] \zeta(s+1).$$

EXEMPLE 115: Dans le cas B=4 et  $\ell=0$ , nous obtenons, pour  $\alpha=1$ ,

$$\Lambda_1^*(s) = \frac{\Gamma(s)}{1 - 4^{-s}} \zeta(s+1)$$

et pour  $\alpha = j$  ou  $j^2$ 

$$\Lambda_{\alpha}^{*}(s) = \frac{\Gamma(s)}{1 - 4^{-s}} \sum_{n \ge 1} \frac{\alpha^{n}}{n^{s+1}} = \frac{\Gamma(s)}{1 - 4^{-s}} \frac{1}{3^{s+1}} L_{\alpha}(s+1).$$

Bien que  $\varphi(3) = 2$ , nous ne scindons pas la somme en deux car  $4 \equiv 1 \mod 3$  et  $\alpha^4 = \alpha$ .

#### <span id="page-185-0"></span>8.2.2 Singularités de $\Lambda^*_{\omega}$

La formule (8.2) montre que la transformée de Mellin de  $\Lambda_{\omega}(t)$  se prolonge en une fonction méromorphe dans le plan complexe et l'étude des singularités de  $\Lambda_{\omega}^*(s)$  permet d'appliquer le théorème des résidus à l'intégrale qui provient de la transformation de Mellin inverse.

Lemme 11. La fonction  $\Lambda_{\omega}^*(s)$  se prolonge en une fonction méromorphe dans le plan complexe. La fonction  $t^{-s}\Lambda_{\omega}^*(s)$  admet pour pôles les entiers négatifs et les  $\chi_{m,k}=2ik\pi/[\varphi(m)\ln B]$ , si  $\alpha=\omega^{B^{\ell}}$  est une racine primitive m-ième. Ces pôles sont simples, sauf 0, qui est triple si  $\alpha=1$  et double si  $\alpha\neq 1$ .

Rappelons que  $\ell$  prend la valeur minimale telle que  $\alpha$  soit une racine a-ième de l'unité, que m est un diviseur de a et que  $\varphi(m)$  est l'indicateur d'Euler de m.

DÉMONSTRATION. La fonction d'Hurwitz est méromorphe dans  $\mathbb C$  avec comme seule singularité un pôle simple en 1 de résidu 1 :

$$\zeta(s+1,h) = \frac{1}{s \to 0} - \psi(h) + \gamma_1(h)s + o(s). \tag{8.5}$$

Ici  $\psi$  désigne la dérivée logarithmique de la fonction  $\Gamma$  d'Euler et on peut considérer que  $\gamma_1(h)$  est définie par cette égalité. Pour  $\beta=1$  la fonction  $L_{\beta}(s)$  est une fonction méromorphe dans le plan complexe avec un pôle simple en 1 de résidu 1 et pour  $\beta$  racine de l'unité différente de 1 et primitive d'ordre t la fonction  $L_{\beta}(s)$  est entière. Dans ce dernier cas nous avons d'ailleurs

$$L_{\beta}(1) = -\sum_{j=1}^{t} \beta^{j} \psi\left(\frac{j}{t}\right).$$

L'égalité

$$\sigma_{\omega}(s) = \sum_{0 \le k \le \ell} \frac{1}{B^{\ell - k} m} L_{\omega^{B^k}}(s)$$

montre que  $\sigma_{\omega}(s)$  est une fonction entière pour tous les  $\omega$  car ou bien la somme est vide ou bien aucun des  $\omega^{B^k}$   $(0 \le k < \ell)$  ne vaut 1. D'autre part l'intégrale eulérienne de seconde espèce,  $\Gamma(s)$ , admet des pôles simples aux entiers négatifs [71, §12.1 p. 236] et la fonction  $(1 - B^{-s\varphi(m)})^{-1}$  a pour pôles les  $\chi_{m,k} = \frac{2ik\pi}{\varphi(m)\ln B}$   $(k \in \mathbb{Z})$ . Ainsi l'intégrande de (8.1),  $t^{-s}\Lambda_{\omega}^*(s)$ , est elle une fonction méromorphe avec des pôles simples sauf 0 qui est triple ou double suivant que  $\alpha = 1$  ou  $\alpha \ne 1$ .

**Lemme 12.** Les résidus de  $t^{-s}\Lambda_{\omega}^*(s)$  sont de la forme suivante ;

— en  $\theta$ , si  $\alpha = 1$ 

$$R\acute{e}s[t^{-s}\Lambda_{\omega}^{*}(s), s = 0] = \frac{\ln^{2} t}{2 \ln B} + \left(\ell - \frac{1}{2}\right) \ln t + \frac{\ln B}{12} + \ell(\ell - 1) \frac{\ln B}{2} - \frac{\gamma^{2} - \frac{\pi^{2}}{6} + 2\gamma_{1}}{2 \ln B} + \sigma_{\omega}(1),$$

et si  $\alpha \neq 1$  le résidu est du premier degré en  $\ln t$  et en  $\ell$ ;

- en  $\chi_{m,k} = 2ik\pi/[\varphi(m) \ln B]$   $(k \neq 0)$ , le résidu est produit de  $(B^{\ell}mt)^{-\chi_{m,k}}$  par une fonction de  $\alpha$ :
- en -n, le résidu est en  $(B^{\ell}mt)^n$ .

DÉMONSTRATION. Si  $\alpha=1$ , le résidu de

$$t^{-s} \Lambda_{\omega}^{*}(s) = \Gamma(s) (B^{\ell} t)^{-s} \left[ \sigma_{\omega}(s+1) + \frac{\zeta(s+1)}{1 - B^{-s}} \right]$$

vaut

$$R\acute{e}s[t^{-s}\Lambda_{\omega}^{*}(s), s = 0] = \frac{\ln^{2} t}{2 \ln B} + \left(\ell - \frac{1}{2}\right) \ln t + \frac{\ln B}{12} + \ell(\ell - 1) \frac{\ln B}{2} - \frac{\gamma^{2} - \frac{\pi^{2}}{6} + 2\gamma_{1}}{2 \ln B} + \sigma_{\omega}(1),$$

ce qui redonne bien le résultat dû à De Bruijn [23] pour l=0, c'est-à-dire  $\omega=1$ .

Ensuite quand l'ordre de  $\alpha$  est différent de 1,  $t^{-s}\Lambda_{\alpha}^*(s)$  est donné par

$$t^{-s} \Lambda_{\omega}^{*}(s) = \Gamma(s) (B^{\ell} t)^{-s} m^{-s-1} \left[ \sigma_{\omega}(s+1) + \frac{1}{1 - B^{-s\varphi(m)}} \sum_{0 \le r < \varphi(m)} B^{-rs} L_{\alpha^{B^{r}}}(s+1) \right],$$

et son résidu en 0 vaut

Rés 
$$\left[t^{-s}\Lambda_{\omega}^{*}(s), s=0\right] = -\frac{1}{m\,\varphi(m)\,\ln B}\ln t \sum_{0 \leq r < \varphi} B^{-r}L_{\alpha^{B^{r}}}(1)$$

#### CHAPITRE 8. VARIATIONS CYCLOTOMIQUES

$$+\frac{1}{m\,\varphi(m)\,\ln B}\sum_{0\leq r<\varphi}B^{-r}L'_{\alpha^{B^r}}(1)$$

$$+\frac{1}{m}\left[\sum_{0\leq r<\varphi(m)}B^{-r}L_{\alpha^{B^r}}(1)\right]\left[\frac{1}{2}-\frac{\gamma}{\varphi(m)\,\ln B}-\frac{\ln(B^{\ell}m)}{\varphi(m)\,\ln B}\right]+\sigma_{\omega}(1).$$

Cette ignoble expression n'a guère d'importance en elle même. Le point remarquable est qu'elle ne comporte pas de  $\ln^2 t$ .

Avec  $\chi_{m,k} = 2ik\pi/[\varphi(m) \ln B]$  et  $k \neq 0$ , le résidu est

$$\operatorname{R\acute{e}s}\left[t^{-s}\Lambda_{\omega}^{*}(s), s = \chi_{m,k}\right] = \frac{1}{m\,\varphi(m)\,\ln B}\Gamma(\chi_{m,k})\left(B^{\ell}mt\right)^{-\chi_{m,k}}\sum_{0 \leq r < \varphi(m)}B^{-r(1+\chi_{m,k})}L_{\alpha^{B^{r}}}(1+\chi_{m,k}).$$

Enfin, pour n entier strictement positif,

$$\operatorname{R\acute{e}s}\left[t^{-s}\Lambda_{\omega}^{*}(s), s = -n\right] = \frac{(-t)^{n}}{n!}(B^{\ell}m)^{n}\left[\sigma_{\omega}(1-n) + \frac{1}{1 - B^{n\varphi(m)}}\sum_{0 \leq r < \varphi(m)} B^{rn}L_{\alpha^{B^{r}}}(1-n)\right].$$

Reprenons les calculs précédents dans des cas simples. Il suffit de considérer le cas  $\ell=0$  car pour  $\ell>0$  seuls les résultats qualitatifs seront utiles.

Exemple 116 : Prenons ce qu'il y a de plus simple : a = 3, B = 2. Le point de départ est l'égalité

$$\Lambda_{\alpha}^{*}(s) = \frac{\Gamma(s)}{1 - 2^{-s\varphi(m)}} \sum_{0 \le r < \varphi(m)} 2^{-rs} \sum_{n=1}^{+\infty} \frac{\alpha^{2^{r}n}}{n^{s+1}}.$$

Etudions le cas  $\alpha = 1$ . Tout d'abord

$$R\acute{e}s[t^{-s}\Lambda^*(s), s = 0] = \frac{\ln^2 t}{2 \ln 2} - \frac{1}{2} \ln t + \frac{\ln 2}{12} - \frac{\gamma^2 - \frac{\pi^2}{6} + 2\gamma_1}{2 \ln 2}$$

résultat déjà fourni par De Bruijn.

Si n > 0,

Rés 
$$[t^{-s}\Lambda^*(s), s = -n] = \frac{(-t)^n}{n!} \frac{\zeta(1-n)}{1-2^n} = -\frac{(-t)^n}{n!} \frac{B_n(1)}{n} \frac{1}{1-2^n}$$

c'est-à-dire

Rés 
$$[t^{-s}\Lambda^*(s), s = -n] = \frac{(-1)^{n+1}t^n}{n \cdot n!} \frac{B_n}{1 - 2^n}$$
.

Nous avons utilisé la formule [71, §13.14 p. 267]

$$\zeta(-n,h) = -\frac{B_{n+1}(h)}{n+1}, \quad n \ge 0, \ 0 < h \le 1.$$

Si  $k \neq 0$  et  $\chi_k = 2ik\pi/\ln 2$ ,

Rés 
$$\left[t^{-s}\Lambda^*(s), s = \chi_k\right] = \frac{1}{\ln 2}\Gamma(\chi_k)t^{-\chi_k}\zeta(1+\chi_k).$$

Passons au cas  $\alpha = \exp(\pm 2i\pi/3)$ . Nous venons de

$$\frac{\Lambda_{\alpha}^{*}(s)}{\Gamma(s)} = \sum_{k \ge 0} 2^{-ks} \sum_{n \ge 1} \frac{\alpha^{2^{k}n}}{n^{s+1}}$$

$$= \frac{1}{1 - 2^{-2s}} \left[ \sum_{n \ge 1} \frac{\alpha^n}{n^{s+1}} + 2^{-s} \sum_{n \ge 1} \frac{\alpha^{2n}}{n^{s+1}} \right]$$

Le terme entre crochets devient en introduisant les fonctions d'Hurwitz

$$\frac{1}{3^{s+1}} \left( \alpha \zeta(s+1, 1/3) + \alpha^2 \zeta(s+1, 2/3) + \zeta(s+1) \right)$$

$$+\frac{2}{6s+1}\left(\alpha^2\zeta(s+1,1/3)+\alpha\zeta(s+1,2/3)+\zeta(s+1)\right)$$

et les deux fonctions entre parenthèses sont entières. Ce sont  $L_{\alpha}(s+1)$  et  $L_{\alpha^2}(s+1)$ . De l'égalité asymptotique

$$\zeta(s+1,h) = \frac{1}{s\to 0} \frac{1}{s} - \psi(h) + \gamma_1(h)s + o(s),$$

il résulte que

$$L_{\alpha}(s+1) = -\left[\alpha\psi(1/3) + \alpha^2\psi(2/3) + \psi(1)\right] + \left[\alpha\gamma_1(1/3) + \alpha^2\gamma_1(2/3) + \gamma_1(1)\right]s + o(s).$$

Nous en tirons

$$L_{\alpha}(s+1) + \frac{1}{2^{s}}L_{\alpha^{2}}(s+1) \underset{s \to 0}{=} -3 \ln 3 + \left[ -3 \ln 3 \left( \gamma + \frac{\ln 3}{2} \right) + \frac{3}{2} \ln 2 \ln 3 + i \frac{\pi}{2} \ln 2 \right] s + o(s).$$

Pour le terme constant, ceci provient de l'égalité

$$\psi(1/3) + \psi(2/3) - 2\psi(1) = -3 \ln 3$$

obtenue grâce à  $\psi(1/3) + \psi(2/3) + \psi(1) = -3(\ln 3 + \gamma)$ . Cette dernière est un cas particulier de

$$\sum_{i=1}^{N} \psi\left(\frac{j}{N}\right) = -N(\ln N + \gamma),$$

qui est conséquence du théorème de multiplication de Gauss Legendre [71,  $\S12.15$  p. 240]. Pour le coefficient de s, nous obtenons d'abord l'expression

$$2\gamma_1(1) - \gamma_1(1/3) - \gamma_1(2/3) + \frac{3}{2}\ln 2 \ln 3 + i\frac{\pi}{2} \ln 2$$

ce qui nous amène à introduire

$$\tau(s) = 2\zeta(s) - \zeta(s, 1/3) - \zeta(s, 2/3)$$

car celle-ci a pour développement

$$\tau(s+1) \underset{s\to 0}{=} -\left[2\psi(1) - \psi(1/3) - \psi(2/3)\right] + \left[2\gamma_1(1) - \gamma_1(1/3) - \gamma_1(2/3)\right]s + o(s).$$

Cependant

$$\tau(s) = 2\zeta(s) - \zeta(s, 1/3) - \zeta(s, 2/3)$$

et

$$3^{s}\zeta(s) = \zeta(s) + \zeta(s, 1/3) + \zeta(s, 2/3),$$

d'où en additionnant

$$\tau(s) = 3(1 - 3^{s-1})\zeta(s)$$

puis

$$\tau(s+1) = -3 \ln 3 - 3 \ln 3 \left[ \gamma + \frac{\ln 3}{2} \right] s + o(s)$$

#### CHAPITRE 8. VARIATIONS CYCLOTOMIQUES

et finalement l'expression de  $L_{\alpha}(s+1)+1/2^{s}L_{\alpha^{2}}(s+1)$ . Ceci fournit le résidu cherché

12 ln 2 Rés 
$$[t^{-s}\Lambda^*(s), s=0] = 6 \ln 3 \ln t + 3 \ln^2 3 - 3 \ln 2 \ln 3 + i\pi \ln 2$$

Passons aux pôles imaginaires purs  $\chi_k = \chi_{3,k} = ik\pi/\ln 2$ . Le résidu vaut

$$\operatorname{R\acute{e}s}\left[t^{-s}\Lambda_{\alpha}^{*}(s), s = \chi_{k}\right] = \frac{1}{2\ln 2}\Gamma(\chi_{k})t^{-\chi_{k}}\left[\sum_{n\geq 1}\frac{\alpha^{n}}{n^{1+\chi_{k}}} + 2^{-\chi_{k}}\sum_{n\geq 1}\frac{\alpha^{2n}}{n^{1+\chi_{k}}}\right].$$

On peut être plus précis en distinguant les indices pairs et impairs. Si l'indice est pair et  $s_k = \chi_{2k}$ , comme  $2^{-\chi_{2k}} = 1$  nous avons

$$\sum_{n>1} \frac{\alpha^n}{n^{1+\chi_{2k}}} + 2^{-\chi_{2k}} \sum_{n>1} \frac{\alpha^{2n}}{n^{1+\chi_{2k}}} = \sum_{n>1} \frac{\alpha^n + \alpha^{2n}}{n^{1+s_k}}$$

et la fonction  $\tau$  utilisée plus haut réapparait. La somme précédente est la valeur en  $s=s_k$  de

$$\frac{\tau(s+1)}{3^{s+1}} = \frac{3(1-3^s)}{3^{s+1}}\zeta(s+1) = (3^{-s}-1)\zeta(s+1)$$

donc

Rés 
$$\left[t^{-s}\Lambda_{\alpha}^{*}(s), s = s_{k}\right] = \frac{1}{2 \ln 2} \Gamma(s_{k}) t^{-s_{k}} (3^{-s_{k}} - 1) \zeta(s_{k} + 1).$$

Si l'indice est impair nous devons prendre la valeur en  $r_k = \chi_{2k+1}$  de

$$\sum_{n>1} \frac{\alpha^n - \alpha^{2n}}{n^{1+s}} = \frac{\epsilon i\sqrt{3}}{3^{s+1}} \left[ \zeta(s+1, 1/3) - \zeta(s+1, 2/3) \right]$$

avec  $\epsilon = \operatorname{sgn} \mathfrak{Im}(\alpha)$ .

Pour les pôles entiers négatifs, nous trouvons

$$\operatorname{R\acute{e}s}\left[t^{-s}\Lambda_{\alpha}^{*}(s), s=-n\right] = \frac{(-t)^{n}3^{n+1}}{1-2^{2n}}\left[\left(\alpha+2^{n-1}\alpha^{2}\right)B_{n}(1/3) + \left(\alpha^{2}+2^{n-1}\alpha\right)B_{n}(2/3) + \left(1+2^{n-1}\right)B_{n}\right].$$

mais cette formule ne va pas servir. Seul son contenu qualitatif est utile.

Exemple 117: Recommençons avec a=3, B=4 et  $\ell=0$ .

Pour  $\alpha=1,$  la transformée de Mellin vaut

$$\Lambda_1^*(s) = \frac{\Gamma(s)}{1 - 4^{-s}} \zeta(s+1)$$

et le résidu en l'origine est donc

Rés 
$$\left[t^{-s}\Lambda_1^*(s), s = 0\right] = \frac{\ln^2 t}{2\ln 4} - \frac{\ln t}{\ln 4} + \frac{\ln^2 4 - 12\gamma_1(1) - 6\gamma^2 + \pi^2}{12\ln 4};$$

de même pour  $\chi_k = \chi_{1,k} = 2ik\pi/\ln 4$ 

Rés 
$$\left[t^{-s}\Lambda_1^*(s), s = \chi_k\right] = \frac{1}{\ln 4}\Gamma(\chi_k)\zeta(1+\chi_k)\exp(-\chi_k \ln t)$$

et pour -n

Rés 
$$[t^{-s}\Lambda_1^*(s), s = -n] = \frac{(-1)^n B_n(1)}{n \cdot n! (4^n - 1)} t^n$$

Pour  $\alpha = j$  ou  $j^2$ , l'égalité

$$\Lambda_{\alpha}^{*}(s) = \frac{\Gamma(s)}{1 - 4^{-s}} \sum_{n \ge 1} \frac{\alpha^{n}}{n^{s+1}} = \frac{\Gamma(s)}{1 - 4^{-s}} \frac{1}{3^{s+1}} L_{\alpha}(s+1)$$

FIGURE 8.3

<span id="page-190-1"></span>En poussant vers la gauche la droite d'intégration, nous récoltons les résidus de  $t^{-s}\Lambda^*(s)$  et le développement de  $\Lambda(t)$ .

fournit pour le pôle 0

$$\operatorname{R\acute{e}s}\left[t^{-s}\Lambda_{\alpha}^{*}(s), s=0\right] = -\frac{L_{\alpha}(1)}{3 \ln 4} \ln t + \frac{L_{\alpha}(1)}{3 \ln 4} \left(\frac{1}{2} \ln 4 - \frac{1}{3} \ln 3 - \gamma\right) + \frac{L_{\alpha}'(1)}{3 \ln 4},$$

pour les  $\chi_k = \chi_{3,k} = ik\pi/\ln 4$ 

Rés 
$$\left[t^{-s}\Lambda_{\alpha}^{*}(s), s = \chi_{k}\right] = \frac{\Gamma(\chi_{k})L_{\alpha}(1+\chi_{k})}{\ln 4 \, 3^{1+\chi_{k}}} \exp\left(-\chi_{k} \ln t\right)$$

avec, rappelons le,

$$L_{\alpha}(s) = \alpha \zeta(s, 1/3) + \alpha^{2} \zeta(s, 2/3) + \zeta(s)$$

et enfin pour le pôle -n

$$\operatorname{R\acute{e}s}\left[t^{-s}\Lambda_{\alpha}^{*}(s), s=-n\right] = \frac{(-1)^{n}3^{n-1}}{n \cdot n!(4^{n}-1)} t^{n} \left[\alpha \mathbf{B}_{n}(1/3) + \alpha^{2} \mathbf{B}_{n}(2/3) + \mathbf{B}_{n}\right].$$

#### <span id="page-190-0"></span>8.2.3 Développement en série de $\Lambda_{\omega}(t)$

Nous reprenons la formule

$$\Lambda_{\omega}(t) = \frac{1}{2i\pi} \int_{c-i\infty}^{c+i\infty} t^{-s} \Lambda_{\omega}^{*}(s) \, ds$$

en modifiant le chemin d'intégration, plus précisément en poussant la droite d'intégration  $\Re \mathfrak{e}(s) = c$  vers la gauche.

Lemme 13. La fonction  $\Lambda_{\omega}(t)$  est égale à la somme des résidus de l'intégrande  $t^{-s}\Lambda_{\omega}^*(s)$ , si t vérifie

$$|t| < \frac{2\pi}{R\ell_m}, \quad \Re \mathfrak{e}(t) > 0.$$

#### CHAPITRE 8. VARIATIONS CYCLOTOMIQUES

DÉMONSTRATION. Tout d'abord (cf. figure 8.3) la droite d'équation  $\Re(s) = c$  est remplacée par la ligne brisée infinie qui va de  $c-i \infty$  à  $c+i \infty$  en passant par les points  $c-\chi_{N+1/2}, -1/2-\chi_{N+1/2}, -1/2+\chi_{N+1/2}, c+\chi_{N+1/2}$  où  $\chi_{N+1/2} = 2i\pi(N+1/2)/[\varphi(m) \ln B]$  et N est un entier. Ceci donne une nouvelle intégrale qui différe de la précédente par la somme des résidus des pôles qui sont à l'intérieur du rectangle de sommets  $c-\chi_{N+1/2}, c+\chi_{N+1/2}, -1/2+\chi_{N+1/2}, -1/2-\chi_{N+1/2}$ . En passant à la limite sur N, on obtient

$$\Lambda_{\omega}(t) = \int_{-1/2 - i\infty}^{1/2 + i\infty} t^{-s} \Lambda_{\omega}^{*}(s) ds$$

$$+ \operatorname{Rés} \left[ t^{-s} \Lambda_{\alpha}^{*}(s), s = 0 \right] + \sum_{k \neq 0} \operatorname{Rés} \left[ t^{-s} \Lambda_{\alpha}^{*}(s), s = \chi_{m,k} \right]$$

car les intégrales sur les segments horizontaux

$$\int_{c-\chi_{N+1/2}}^{-1/2-\chi_{N+1/2}} t^{-s} \Lambda_{\omega}^*(s) \, ds, \quad \int_{-1/2+\chi_{N+1/2}}^{c+\chi_{N+1/2}} t^{-s} \Lambda_{\omega}^*(s) \, ds$$

tendent vers 0 quand N tend vers l'infini si  $\Re \mathfrak{c}(t) > 0$ . Reprenons en effet l'expression de  $\Lambda_{\omega}^*(s)$ :

$$\Lambda_{\omega}^*(s) = \Gamma(s) \sum_{k=0}^{\ell-1} B^{-ks} \sum_{n=1}^{+\infty} \frac{\omega^{B^k n}}{n^{s+1}} + \frac{1}{1 - B^{-s\varphi(m)}} \Gamma(s) \sum_{0 \leq r < \varphi(m)} B^{-(r+\ell)s} \sum_{n=1}^{+\infty} \frac{\omega^{B^{(r+\ell)} n}}{n^{s+1}}.$$

Le premier terme

$$\Gamma(s) \sum_{k=0}^{\ell-1} B^{-ks} \sum_{n=1}^{+\infty} \frac{\omega^{B^k n}}{n^{s+1}}$$

est la transformée de Mellin de

$$\sum_{k=0}^{\ell-1} \ln \left( 1 - \omega^{B^k} e^{-B^k t} \right)^{-1}$$

qui est analytique dans le demi-plan  $\mathfrak{Re}(s) > 0$ , donc [28, p. 115] ce premier terme est un

$$O\left(\exp\left[-\left(\frac{\pi}{2} - \epsilon\right)|y|\right]\right)$$

pour tout  $\epsilon > 0$  (avec  $y = \mathfrak{Im}(s)$ ). De la même façon

$$\Gamma(s) \sum_{0 \le r < \varphi(m)} B^{-(r+\ell)s} \sum_{n=1}^{+\infty} \frac{\omega^{B^{(r+\ell)}n}}{n^{s+1}}$$

est la transformée de

$$\sum_{k=\ell}^{\ell+\varphi(m)-1} \ln\left(1-\omega^{B^k} e^{-B^k t}\right)^{-1}$$

et nous obtenons une majoration du même type. Quant à

$$\frac{1}{1 - B^{-s\varphi(m)}}$$

il est majoré par 1, parce que le segments horizontaux passent à mi-chemin entre les pôles. D'autre part le module de  $|t^{-s}|$  est

$$\exp\left(-\Re \mathfrak{e}(s)\ln|t|+y\operatorname{Arg} t\right)$$

d'où un majorant en

$$\left[-|y|\left(\frac{\pi}{2}-\epsilon\right)+y \operatorname{Arg} t\right] O\left(\frac{\sqrt{|t|}}{\ln|t|}\right)$$

ainsi que le résultat annoncé. En prime l'intégrale tend uniformément vers 0 si l'on impose

$$|\operatorname{Arg} t| \le \frac{\pi}{2} - \delta.$$

Ensuite l'intégrale sur la droite  $\Re \mathfrak{e}(s) = -1/2$  est remplacée par l'intégrale sur la droite  $\Re \mathfrak{e}(s) = -N-1/2$  en collectant au passage les résidus. De plus l'intégrale sur cette dernière droite tend vers 0 quand N tend vers l'infini si

$$|B^{\ell}mt| < 2\pi.$$

En effet la fonction  $\Lambda_{\omega}^*(s)$  est essentiellement une combinaison linéaire de fonctions  $\Gamma(s)$   $\zeta(s+1,h)$ . Or

$$\frac{2}{(2\pi)^s}\Gamma(s)\,\zeta(s,h) = \frac{1}{\cos\pi s/2} \sum_{n\geq 1} \frac{\cos 2n\pi h}{n^{1-s}} + \frac{1}{\sin\pi s/2} \sum_{n\geq 1} \frac{\sin 2n\pi h}{n^{1-s}}$$

en supposant  $\mathfrak{Re}(s) < 0$  et  $s \notin \mathbb{Z}$  [69, pp. 36–37]. Il en résulte qu'avec s = -N - 1/2 + iy et en utilisant

$$\Gamma(s)\,\zeta(s+1,h) = \frac{1}{s}\Gamma(s+1)\,\zeta(s+1,h)$$

nous obtenons la majoration

<span id="page-192-0"></span>
$$|\Gamma(s)\,\zeta(s+1,h)| < \frac{1}{\sqrt{(N+1/2)^2 + y^2}} \frac{(2\pi)^{-N+1/2}}{2} e^{-\frac{\pi}{2}|y|} \zeta(N+1/2).$$

Il suffit de savoir que

$$|\Gamma(s)\zeta(s+1,h)| < \frac{C}{\sqrt{N^2 + y^2}} \frac{e^{-\frac{\pi}{2}|y|}}{(2\pi)^N},$$
 (8.6)

où  ${\cal C}$  est une constante absolue. Nous trouvons ainsi

$$\left| \frac{\Gamma(s)\sigma_{\omega}(s+1)t^{-s}}{B^{\ell s}m^{s+1}} \right| \le C_1 \left( \frac{|t|B^{\ell}m}{2\pi} \right)^{N+1/2} \frac{e^{-\frac{\pi}{2}|y|}}{\sqrt{N^2 + y^2}}$$

et

$$\left| \frac{\Gamma(s) \, t^{-s}}{B^{\ell s} m^{s+1}} \frac{1}{1 - B^{-s\varphi(m)}} \sum_{0 \le r < \varphi(m)} B^{-rs} L_{\alpha^{B^r}}(s+1) \right| \le \frac{C_2}{B^{N+1/2} - 1} \left( \frac{|t| B^{\ell} m}{2\pi} \right)^{N+1/2} \frac{e^{-\frac{\pi}{2}|y|}}{\sqrt{N^2 + y^2}}$$

avec  $C_1$  et  $C_2$  ne dépendant que de B, m et  $\ell$ . Précisons un peu d'où vient la dernière majoration. L'inégalité (8.6) permet de majorer les

$$\Gamma(s)L_{\alpha^{B^r}}(s+1)$$

et et ceci fait apparaître

$$\frac{1}{\left|1 - B^{-s\varphi(m)}\right|} \sum_{0 \le r < \varphi(m)} B^{(N+1/2)r}.$$

Il suffit alors d'écrire

$$\frac{1}{1-B^{-s\varphi(m)}} = -\frac{B^{s\varphi(m)}}{1-B^{s\varphi(m)}} = -\sum_{n\geq 1} B^{ns\varphi(m)}$$

et de majorer la série des modules. À nouveau l'intégrale sur la droite verticale est convergente grâce à une décroissance exponentielle qui vient du

$$\frac{e^{-\frac{\pi}{2}|y|}}{\sqrt{N^2 + y^2}}$$

De plus le terme

$$\left(\frac{|t|B^\ell m}{2\pi}\right)^{N+1/2}$$

#### CHAPITRE 8. VARIATIONS CYCLOTOMIQUES

montre que l'intégrale tend vers 0 quand N tend vers l'infini si

$$|t| < \frac{2\pi}{B^{\ell}m}$$

comme annoncé. On pourrait aussi dire que la série des résidus en les entiers strictement négatifs est une série entière en t, disons  $q_{\omega}(t)$ . Son rayon de convergence au moins égal à  $2\pi/B^{\ell}m$  et la fonction analytique qu'elle définit est nulle en 0.

Ainsi  $\Lambda_{\omega}(t)$  est égale à la somme des résidus précédemment calculés si t est dans un demi-disque

$$\mathfrak{Re}(t) > 0, \quad |t| < \frac{2\pi}{B^{\ell}a}.$$

Les convergences des séries sont uniformes sous l'hypothèse plus stricte :

$$|\operatorname{Arg} t| \le \frac{\pi}{2} - \delta, \quad |t| \le r < \frac{2\pi}{B^{\ell}a}.$$

Nous obtenons pour  $\Lambda_{\omega}(t)$  un développement en série essentiellement constitué de quatre termes, respectivement un terme logarithmique, un terme constant, une série oscillante et une série entière.

<span id="page-193-0"></span>Lemme 14. Soit  $\omega$  une racine  $aB^{\ell}$ -ième de l'unité et  $\alpha = \omega^{B^{\ell}}$  la racine a-ième de l'unité associée, qui est une racine primitive m-ième de l'unité. Pour

$$|t| < \frac{2\pi}{R^{\ell}m}, \quad \mathfrak{Re}(t) > 0,$$

la fonction  $\Lambda_{\omega}(t)$  se décompose en la somme de quatre termes,

- un terme logarithmique, qui vaut  $\frac{\ln^2 t}{2 \ln B} + \left(\ell \frac{1}{2}\right) \ln t$ , si  $\omega$  est une racine majeure (m = a), ou  $-\frac{\lambda_{\alpha}}{\ln B} \ln t$ , si  $\omega$  est mineure (m est un diviseur strict de a);
- une constante  $a_{\omega}$  de la forme  $t(\ell) + \sigma_{\omega}(1)$ , où  $t(\ell)$  est un polynôme du premier degré en  $\ell$  si  $\omega$  est mineure et du second degré, avec coefficient dominant  $\ln B/2$ , si  $\omega$  est majeure;
- un terme oscillant  $p_{\omega}\left(\frac{\ln t}{\varphi(m) \ln B}\right)$ , où  $p_{\omega}(v)$  est une une fonction 1-périodique, analytique dans la bande  $|\mathfrak{Im}(v)| < \frac{\pi}{2 \varphi(m) \ln B}$ , qui est définie comme somme d'une série de Fourier uniformément convergente dans les bandes  $|\mathfrak{Im}(v)| < (1-\epsilon) \frac{\pi}{2 \varphi(m) \ln B}$ ;
- une fonction  $q_{\omega}(t)$ , analytique dans le disque  $|t| < 2\pi/mB^{\ell}$ , nulle en 0.

DÉMONSTRATION. Les  $\chi_{m,k}$  apportent une série oscillante

$$\tilde{p}_{\omega}(t) = \sum_{k \neq 0} c_{\omega,k} \exp\left(2ik\pi \frac{\ln t}{\varphi(m) \ln B}\right)$$

avec

$$c_{\omega,k} = \frac{1}{a\varphi(m)\ln B} \Gamma(\chi_{m,k}) \left(B^{\ell}mt\right)^{-\chi_{m,k}} \sum_{0 \le r < \varphi(m)} B^{-r(1+\chi_{m,k})} L_{\alpha^{B^r}} (1+\chi_{m,k})$$

ou encore avec

$$v = \frac{\ln t}{\varphi(m) \, \ln B}$$

$$p_{\omega}(v) = \sum_{k \neq 0} c_{\omega,k} \exp(2ik\pi v).$$

Comme

$$|\Gamma(\chi_{m,k})| \underset{k \to \pm \infty}{\sim} \sqrt{2\pi} \exp \left[ -\frac{\pi^2 |k|}{\varphi(m) \ln B} \right] / \sqrt{\frac{2\pi |k|}{\varphi(m) \ln B}}$$

et [71, p. 275]

$$\left| \sum_{0 \le r < \varphi(m)} B^{-r(1+\chi_{m,k})} L_{\alpha^{B^r}} (1+\chi_{m,k}) \right| \underset{k \to \pm \infty}{=} O(\ln|k|),$$

nous avons

$$c_{\omega,k} \underset{k \to \pm \infty}{=} O\left(\frac{\ln |k|}{|k|^{1/2}} \exp\left[-\frac{\pi^2 |k|}{\varphi(m) \ln B}\right]\right).$$

Il faut remarquer que cette majoration est indépendante de  $\ell$ , car celui-ci n'intervient que par  $B^{-\ell\chi_{m,k}}$ , qui est de module 1. Ainsi la série

$$p_{\omega}(v) = \sum_{k \neq 0} c_{\omega,k} \exp(2ik\pi v).$$

converge dans la bande

$$\mathcal{B}_m : |\mathfrak{Im}(v)| < \frac{\pi}{2\,\varphi(m)\,\ln B}$$

et définit une fonction analytique admettant la période 1. De plus la convergence est uniforme dans les bandes

$$\mathcal{B}_{m,\epsilon} : |\mathfrak{Im}(v)| < (1 - \epsilon) \frac{\pi}{2 \varphi(m) \ln B}$$

et  $p_{\omega}(v)$  est uniformément bornée dans les  $\mathcal{B}_{m,\epsilon}$  avec une borne indépendante de  $\ell$ .

Le pôle 0 fournit un terme en  $\ln t$  dont l'expression dépend de l'ordre de  $\alpha$ . Si  $\alpha = 1$ , un  $\ln^2 t$  apparait,

$$d_{\omega}(t) = \frac{\ln^2 t}{2 \ln B} + \left(\ell - \frac{1}{2}\right) \ln t.$$

Si  $\alpha \neq 1$ , il y a seulement un  $\ln t$ ,

$$d_{\omega}(t) = -\frac{\ln t}{a\varphi(m) \ln B} \sum_{0 \le r < \varphi(m)} B^{-r} L_{\alpha^{B^r}}(1).$$

Il reste un terme qui ne dépend pas de t mais seulement de  $\omega$  (et donc de  $\ell$  et  $\alpha$ ). Pour  $\alpha = 1$  il s'écrit

$$a_{\omega} = \frac{\ln B}{12} + \ell(\ell - 1) \frac{\ln B}{2} - \frac{\gamma^2 - \frac{\pi^2}{6} + 2\gamma_1}{2 \ln B} + \sigma_{\omega}(1)$$

et nous remarquons qu'il est du second degré en  $\ell$ . Pour  $\alpha \neq 1$  il est de la forme

$$a_{\omega} = b_{\alpha}(\ell) + \sigma_{\omega}(1),$$

où  $b_{\alpha}$  est un binôme du premier degré en  $\ell$  dont les coefficients ne dépendent que de  $\alpha$ .

#### <span id="page-194-0"></span>8.2.4 Développement en série de $F_{\omega}(t)$

Revenons à l'étude de

$$f_{a,B}(z) = \prod_{k=0}^{+\infty} \frac{1}{\Phi_a(z^{B^k})}.$$

#### CHAPITRE 8. VARIATIONS CYCLOTOMIQUES

En posant

$$F_{\omega}(t) = \ln f_{a,B}(\omega e^{-t}),$$

nous avons

$$F_{\omega}(t) = \sum_{d|a} \mu(a/d) \Lambda_{\omega^d}(dt)$$

et si ω est une racine aB` -i`eme de l'unit´e, les d´eveloppements obtenus pr´ec´edemment s'appliquent. La distinction introduite entre les racines majeures et les racines mineures est justifi´ee par le lemme suivant.

Lemme 15. Soit ω une racine aB` -i`eme de l'unit´e. Le d´eveloppement de Fω(t) comporte un terme en ln<sup>2</sup> t si et seulement si ω est une racine majeure.

Demonstration ´ . Si ω est une racine aB` -i`eme de l'unit´e, son ordre s'´ecrit mb, o`u m divise a et b divise B` . Si d divise a, alors ω d est d'ordre

$$\frac{mb}{\operatorname{pgcd}(d,mb)} = \frac{mb}{\operatorname{pgcd}(d,m)}.$$

La racine ω <sup>d</sup> apporte un ln<sup>2</sup> t uniquement dans le cas o`u le α associ´e vaut 1 ; il ne peut donc apparaˆıtre un ln<sup>2</sup> t dans le d´eveloppement de Fω(t) que si pgcd(d, m) = m, ce qui impose que m divise d.

Prenons donc un ω d'ordre mb avec m | d et b | B` . Le coefficient de ln<sup>2</sup> t dans Fω(t) est

$$\sum_{m|d|a} \mu\left(a/d\right)$$

o`u la somme porte sur les d qui sont multiples de m et divisent a, c'est-`a-dire en posant a = km et d = `m

$$\sum_{\ell\mid k}\mu\left(k/\ell\right).$$

Ceci vaut 0, sauf si k = 1, grˆace aux propri´et´es de la fonction de M¨obius. Ainsi il n'apparaˆıt un ln<sup>2</sup> t que si m = a, id est ω est une racine d'ordre ab, c'est-`a-dire une racine B` -i`eme d'une racine primitive d'ordre a.

En additionnant les diff´erentes contributions pond´er´ees par la fonction de M¨obius, on obtient une ´ecriture de la forme annonc´ee dans la proposition [58](#page-183-1) page . Commen¸cons par ´etudier les racines majeures, en rappelant que les fonctions σ<sup>ω</sup> et L<sup>α</sup> ont ´et´e d´efinies par les ´egalit´es [8.3](#page-184-2) et [8.4](#page-185-1) page .

<span id="page-195-0"></span>Lemme 16. Si ω est une racine majeure, Fω(t) admet le d´eveloppement

$$F_{\omega}(t) = \frac{\ln^2 t}{2 \ln B} + (\ell + \kappa - \frac{\lambda_{\alpha}}{\ln B}) \ln t + A_{\omega} + P_{\omega} \left(\frac{\ln t}{\varphi(a) \ln B}\right) + Q_{\omega}(t),$$

pour les t v´erifiant

$$|t|<\frac{2\pi}{B^{\ell}a},\quad \Re \mathfrak{e}(t)>0.$$

De plus il y a convergence uniforme de la s´erie de Fourier P<sup>ω</sup> et de la s´erie enti`ere Qω, sous les conditions

$$|t| \le (1 - \epsilon_1) \frac{2\pi}{B^{\ell} a}, \quad |\operatorname{Arg} t| \le (1 - \epsilon_2) \frac{\pi}{2}.$$

Les nombres κ et λ<sup>α</sup> sont d´efinis par

$$\kappa = -\frac{1}{2} + \frac{\ln a}{\ln B},$$

$$\lambda_{\alpha} = \sum_{B = I/J} \frac{\mu(d)}{d \varphi(d)} \sum_{\alpha \in I/J} B^{-r} L_{\alpha^{B^r a/d}}(1).$$

d|a,d6=1

Le terme constant A<sup>ω</sup> s'´ecrit

$$A_{\omega} = T_{\alpha}(\ell) + \Sigma_{\omega}.$$

0≤r<ϕ(d)

Le terme Tα(`) est un binˆome du second degr´e en `, dont les coefficients ne d´ependent que de α et dont le coefficient dominant est ln B /2. Enfin

$$\Sigma_{\omega} = \sum_{d|a} \mu(a/d) \sigma_{\omega^d}(1).$$

Demonstration ´ . Explicitons les diff´erents termes, en employant les mˆemes notations que dans le lemme [14](#page-193-0) page . Nous posons

$$Q_{\omega}(t) = \sum_{d|a} \mu(a/d) q_{\omega^d}(dt)$$

et il suffit de savoir que le rayon de convergence de cette s´erie enti`ere vaut au moins 2π/B`a et que Qω(0) = 0. La partie oscillante vaut

$$\tilde{P}_{\omega}(t) = \sum_{d|a} \mu(a/d) \tilde{p}_{\omega^d}(dt)$$

et avec

$$v = \frac{\ln t}{\varphi(a) \, \ln B}$$

nous constatons que

$$\tilde{P}_{\omega}(t) = P_{\omega}(v),$$

o`u Pω(v) est une fonction qui admet la p´eriode 1 et qui est analytique dans la bande

$$|\mathfrak{Im}(v)| < \frac{\pi}{2\,\varphi(a)\,\ln B}.$$

De plus elle est uniform´ement born´ee dans les bandes

$$\mathcal{B}_{\epsilon} : |\mathfrak{Im}(v)| < (1 - \epsilon) \frac{\pi}{2 \varphi(a) \ln B}$$

avec une borne qui est ind´ependante de `.

Dans le terme

$$\sum_{d|a} \mu(a/d) d_{\omega^d}(dt),$$

il faut traiter `a part le diviseur d = a car l'expression de dω<sup>a</sup> (at) est diff´erente des autres. Nous avons

$$d_{\omega^a}(at) = \frac{\ln^2 at}{2 \ln B} + \left(\ell - \frac{1}{2}\right) \ln at,$$

ce qui nous fournit le terme logarithmique

$$\frac{\ln^2 t}{2\ln B} + \left(\ell - \frac{1}{2} + \frac{\ln a}{\ln B}\right) \ln t.$$

#### CHAPITRE 8. VARIATIONS CYCLOTOMIQUES

Les diviseurs stricts de a fournissent le terme logarithmique

$$-\frac{\ln t}{(a/d)\,\varphi(a/d)\,\ln B} \sum_{0 \le r \le \varphi(a/d)} B^{-r} L_{\alpha^{B^r d}}(1).$$

Ainsi en posant

$$\kappa = -\frac{1}{2} + \frac{\ln a}{\ln B}$$

et

$$\lambda_{\alpha} = \sum_{d|a,d\neq 1} \frac{\mu(d)}{d\,\varphi(d)} \sum_{0 \le r < \varphi(d)} B^{-r} L_{\alpha^{B^r a/d}}(1),$$

le terme logarithmique est

$$D_{\omega}(t) = \frac{\ln^2 t}{2 \ln B} + \ln t \left( \ell + \kappa - \frac{\lambda_{\alpha}}{\ln B} \right).$$

Enfin il y a un terme constant  $A_{\omega}$ . Il comporte en particulier une combinaison des  $a_{\omega^d}$  et il faut encore distinguer le cas d=a, qui fournit

$$\frac{\ln B}{12} + \ell(\ell - 1) \frac{\ln B}{2} - \frac{\gamma^2 - \frac{\pi^2}{6} + 2\gamma_1}{2 \ln B} + \sigma_{\omega^a}(1).$$

Le reste ne donne que des termes du premier degré en  $\ell$ ,

$$-\ell \sum_{d|a,d\neq a} \frac{\mu(a/d)}{a/d \varphi(a/d)} \sum_{0 \le r < \varphi} B^{-r} L_{\alpha^{B^r d}}(1),$$

et  $A_{\omega}$  apparaît sous la forme

$$A_{\omega} = T_{\alpha}(\ell) + \Sigma_{\omega},$$

où  $T_{\alpha}$  est un binôme du second degré en  $\ell$ , dont les coefficients ne dépendent que de  $\alpha$  et

$$\Sigma_{\omega} = \sum_{d|a} \mu(a/d) \sigma_{\omega^d}(1).$$

П

Nous remarquons que le coefficient de  $\ell^2$  dans  $T_{\alpha}(\ell)$  est  $\frac{\ln B}{2}$ .

Passons maintenant aux racines mineures.

<span id="page-197-0"></span>Lemme 17. Si  $\omega$  est une racine mineure et  $\alpha = \omega^{B^{\ell}}$  est une racine primitive m-ième, la fonction  $F_{\omega}(t)$  admet le développement

$$F_{\omega}(t) = -\lambda_{\alpha} \ln t + A_{\omega} + P_{\omega} \left( \frac{\ln t}{\varphi(m) \ln B} \right) + Q_{\omega}(t),$$

pour les t vérifiant

$$|t| < \frac{2\pi}{B^{\ell}m}, \quad \mathfrak{Re}(t) > 0,$$

avec des définitions similaires au cas majeur. Précisons que le terme  $A_{\omega}$  s'écrit

$$A_{\omega} = T_{\omega}(\ell) + \Sigma_{\omega}$$

où  $T_\omega$  est seulement du premier degré en  $\ell$  et  $\Sigma_\omega$  vaut encore

$$\Sigma_{\omega} = \sum_{d|a} \mu(a/d) \sigma_{\omega^d}(1).$$

Demonstration ´ . Il faut regrouper les contributions des ω <sup>d</sup> pond´er´ees par la fonction de M¨obius, suivant les diviseurs d de a. La racine de l'unit´e ω d est d'ordre un diviseur de B` si et seulement si m divise d et nous scindons l'ensemble des diviseurs de a en deux suivant que m divise d ou non. La lettre δ d´esigne le pgcd de m et d.

Dans la somme sur les d multiples de m

$$\sum_{m|d|a} \mu(a/d) \left[ \frac{\ln^2 dt}{2 \ln B} + \left( \ell - \frac{1}{2} \ln dt \right) \right],$$

les ln<sup>2</sup> t disparaissent comme annonc´e, mais il reste

$$\frac{\ln t}{\ln B} \sum_{m|d\,|a} \mu(a/d) \, \ln d + \frac{1}{2\, \ln B} \sum_{m|d\,|a} \mu(a/d) \, \ln^2 d + \left(\ell - \frac{1}{2}\right) \sum_{m|d\,|a} \mu(a/d) \, \ln d.$$

Quant `a la somme sur les d non multiples de m, elle nous fournit

$$-\frac{\ln t}{\ln B} \left[ \sum_{m \nmid d \mid a} \frac{\mu(a/d)}{m/\delta} \sum_{0 \le r < \varphi(m/\delta)} B^{-r} L_{\alpha^{B^r d}}(1) \right]$$

comme terme logarithmique et

$$-\frac{1}{\ln B} \left[ \sum_{m \nmid d \mid a} \frac{\mu(a/d) \ln d}{m/\delta \ \varphi(m/\delta)} \sum_{0 \le r < \varphi(m/\delta)} B^{-r} L_{\alpha^{B^r d}}(1) \right]$$

comme terme constant. La partie logaritmique se r´esume donc dans le coefficient λα, qui vaut

$$\lambda_{\alpha} = -\frac{1}{\ln B} \sum_{m \mid d \mid a} \mu(a/d) \, \ln d + \frac{1}{\ln B} \left[ \sum_{m \nmid d \mid a} \frac{\mu(a/d)}{m/\delta \, \varphi(m/\delta)} \sum_{0 \leq r < \varphi(m/\delta)} B^{-r} L_{\alpha^{B^r d}}(1) \right].$$

Comme nous venons de le voir, il y a un terme constant

$$\frac{1}{2 \ln B} \sum_{m|d|a} \mu(a/d) \ln^2 d + \left(\ell - \frac{1}{2}\right) \sum_{m|d|a} \mu(a/d) \ln d - \frac{1}{\ln B} \left[ \sum_{m\nmid d|a} \frac{\mu(a/d) \ln d}{m/\delta \ \varphi(m/\delta)} \sum_{0 \le r < \varphi(m/\delta)} B^{-r} L_{\alpha^{Brd}}(1) \right]$$

comme r´esidu du terme logarithmique. Les d multiples de m fournissent

$$\sum_{m|d|a} \mu(a/d) \sigma_{\omega^d}(1)$$

et les d non multiples de m am`enent une horreur sans non. En regroupant ces termes constants, nous obtenons un A<sup>ω</sup> qui s'´ecrit

$$A_{\omega} = T_{\omega}(\ell) + \Sigma_{\omega}.$$

Le T<sup>ω</sup> est du premier degr´e en `, avec un coefficient dominant qui vaut

$$\sum_{m|d|a} \mu(a/d) \ln d + \sum_{m\nmid d|a} \frac{1}{m/\delta \varphi(m/\delta)} \sum_{0 \le r < \varphi(m/\delta)} B^{-r} L_{\alpha^{B^r d}}(1)$$

et le Σ<sup>ω</sup> s'obtient en regroupant toutes les contributions en σ. Il vaut

$$\Sigma_{\omega} = \sum_{d|a} \mu(a/d) \sigma_{\omega^d}(1).$$

FIGURE 8.4

Les variations du module de  $F_1(t) + (n+1)t$  pour a = 3, B = 2 et n = 100. L'échelle est logarithmique et t varie dans le rectangle  $[0, 01, 0, 05] \times [0, \pi]$ . Ici  $\rho = 0, 03679416640$ .

Exemple 118: Reprenors le cas test, a=3, B=2. Ici  $\alpha=\exp(\pm 2i\pi/3)$   $(\ell=0)$  et

$$F_{\alpha}(t) = \Lambda_1(3t) - \Lambda(t).$$

Pour  $|t| < 4\pi/3$  et  $|\operatorname{Arg} t| < \pi/2$ , nous avons

$$F_{\alpha}(t) = \frac{\ln^2 t}{2 \ln 2} - \frac{\ln t}{2} \left( 1 - \frac{\ln 3}{\ln 2} \right) + A_{\alpha} + P_{\alpha}(v) + Q_{\omega}(t)$$

avec  $v = \ln t/2 \ln 2$ .

La fonction oscillante  $P_{\alpha}$  se décompose en deux. Il y a une première partie relative aux  $\chi_{2k} = \chi_{3,2k}$  et indépendante de  $\alpha$ :

$$P_0(v) = \frac{1}{2 \ln 2} \sum_{k \to 0} \Gamma(\chi_{2k}) \zeta(1 + \chi_{2k}) (3^{-\chi_{2k}} + 1) \exp(-4ik\pi v)$$

et une seconde relative aux  $\chi_{2k+1} = \chi_{3,2k+1}$  et qui ne dépend de  $\alpha$  que par  $\epsilon = \operatorname{sgn} \mathfrak{Im}(\alpha)$ :

$$P_{\alpha,1}(v) = \frac{-\epsilon}{2\sqrt{3}\ln 2} \sum_{k} \Gamma(\chi_{2k+1}) 3^{-\chi_{2k+1}} \left[ \zeta(1 + \chi_{2k+1}, 1/3) - \zeta(1 + \chi_{2k+1}, 2/3) \right] \exp(-(4k+2)i\pi v).$$

D'autre part

$$A_{\alpha} = -\frac{1}{12\,\ln 2} \left( -3\,\ln^2 3 + 3\,\ln 2\,\ln 3 - \ln^2 2 + 6\gamma^2 - \pi^2 + 12\gamma_1 \right) - \epsilon \frac{i\pi}{12}$$

ce que nous notons  $A_{\alpha} = A - \epsilon i\pi/12$ .

#### <span id="page-199-0"></span>8.3 Méthode de col

Le coefficient de  $z^n$  dans le développement de Taylor de

$$f(z) = \prod_{k \ge 0} \frac{1}{\Phi_a(z^{B^k})}$$

vaut, d'apr`es la formule de Cauchy,

$$\frac{1}{2i\pi} \int_C \frac{f(z)}{z^{n+1}} \, dz,$$

o`u C est un lacet entourant l'origine. Les d´eveloppements obtenus vont guider le choix du contour d'int´egration C.

Nous privil´egions les racines primitives a-i`emes de l'unit´e, Ω, qui vont donner la contribution la plus importante dans l'int´egrale. Le d´eveloppement local de la proposition [58](#page-183-1) page ,

$$F_{\Omega}(t) = \frac{\ln^2 t}{2 \ln B} + \left(\kappa - \frac{\lambda_{\Omega}}{\ln B}\right) \ln t + A_{\Omega} + P_{\Omega}\left(\frac{\ln t}{\varphi(a) \ln B}\right) + Q_{\Omega}(t),$$

permet d'approcher l'int´egrande

$$\frac{f(z)}{z^n} = \Omega^{-n} \exp(F_{\Omega}(t) + nt) \qquad (z = \Omega e^{-t})$$

par l'expression

$$\Omega^{-n} \exp \left[ \frac{\ln^2 t}{2 \ln B} + \kappa \ln t + nt \right].$$

L'´equation de col [\[24,](#page-229-25) chap. 5]

$$\frac{\ln \rho}{\ln B} + n\rho + \kappa = 0$$

s'obtient en ´ecrivant que la d´eriv´ee de

$$\frac{\ln^2 t}{2\ln B} + \kappa \ln t + nt$$

est nulle en t = ρ, avec le nombre κ toujours donn´e par

$$\kappa = -\frac{1}{2} + \frac{\ln a}{\ln B}.$$

Nous choisissons alors comme lacet C un cercle de rayon e −ρ . Ce cercle passe approximativement par les cols qui font face aux racines primitives a-i`emes, mais ces cols ne sont pas exactement sur les rayons quand les λ<sup>Ω</sup> ne sont pas r´eels. Cependant la diff´erence sur les arguments est un O(1/n) et ceci ne perturbera pas trop les calculs. Pr´ecisons en effet les ordres de grandeur de ρ et ln ρ. En utilisant la fonction W, r´eciproque de xe<sup>x</sup> , le nombre ρ s'exprime par

$$n\rho \ln B = W(n \ln B e^{-\kappa \ln B}).$$

La fonction W admet le d´eveloppement asymptotique [\[24,](#page-229-25) p. 25]

$$W(x) = \lim_{x \to +\infty} \ln x - \ln \ln x + o(1)$$

d'o`u les approximations

$$n\rho \ln B = \lim_{n \to +\infty} \ln n - \ln \ln n + \kappa + \ln \ln 2 + o(1)$$

et

$$\ln \rho = \lim_{n \to +\infty} -\ln n + \ln \ln n - \ln \ln 2 + o(1).$$

Pour faciliter l'expression, nous introduisons la d´efinition suivante.

FIGURE 8.5 Le contour d'intégration est recouvert par de petits onglets dans lesquels les développements locaux s'appliquent.

**Définition 48.** Une fonction est dite exponentiellement petite ou négligeable si elle est négligeable devant le produit de  $\exp(\ln^2 n/2 \ln B)$  par une quelconque puissance négative de  $\ln n$ .

En particulier le produit de  $\exp(\ln^2 n/2 \ln B)$  et 1/n est exponentiellement petit.

Par le changement de variables  $z=\exp(-t)$ , l'intégration se fait sur le segment défini par  $t=\rho-i\theta$  avec  $\theta\in[0,2\pi]$ . Nous recouvrons ce segment par des onglets de sommets les  $t_k=\frac{2ik\pi}{aB^L}$  avec  $0\leq k< aB^L$  et de demi-angle au sommet  $\theta_0$ . Evidemment il faut déterminer un L adéquat, ce qui fait l'objet du lemme suivant. L'intégrale éclate en  $N=aB^L$  intégrales

$$I_{\omega} = \frac{\omega^{-n} e^{n\rho}}{2\pi} \int_{-\pi/N}^{\pi/N} f(\omega e^{-\rho} e^{i\theta}) e^{-in\theta} d\theta$$

où  $\omega$  est l'une quelconque des racines N-ièmes de l'unité et pour chacune d'elles les développements vus dans la première partie sont applicables.

Lemme 18.  $Si \theta_0 \in ]0, \pi/2[$  vérifie

$$\frac{\sqrt{3}}{2} > B\cos\theta_0$$

et L est le premier entier tel que

$$\cos\theta_0 \frac{2\pi}{a\rho} < B^L < \frac{\sqrt{3}}{2} \frac{2\pi}{a\rho},$$

nous avons

$$\frac{1}{2i\pi} \int_C \frac{f(z)}{z^{n+1}} dz = \sum_{\omega} I_{\omega},$$

où la somme porte sur les  $\omega$ , racines  $aB^L$ -ièmes de l'unité, et l'égalité

$$L = -\frac{\ln \rho}{\ln B} - \frac{\ln a}{\ln B} + \frac{\ln(2\pi \cos \theta_0)}{\ln B} + \delta$$

avec  $0 < \delta \le 1$ .

DÉMONSTRATION. Le fait que la droite d'intégration soit toute entière dans la bande verticale la plus large recouverte par les onglets impose

$$\cos \theta_0 \frac{2\pi}{aB^L} < \rho < \frac{\sqrt{3}}{2} \frac{2\pi}{aB^L}$$

ou encore

$$\cos\theta_0 \frac{2\pi}{a\rho} < B^L < \frac{\sqrt{3}}{2} \frac{2\pi}{a\rho}.$$

Si  $\theta_0$  est assez proche de  $\pi/2$  pour que

$$\frac{\sqrt{3}}{2} > B\cos\theta_0,$$

il existe une puissance de B qui satisfait à cet encadrement et nous choisissons par exemple la plus petite. L'encadrement fournit tout de suite l'expression de L.

Le traitement est différent suivant que  $\omega$  est majeure ou mineure. Dans le premier cas, nous utilisons la méthode de Laplace; dans le second, un traitement plus grossier suffira.

<span id="page-202-0"></span>**Proposition 59.** Soient  $\omega$  une racine  $aB^L$  de l'unité et  $\alpha$  la racine a-ième de l'unité, qui lui est associée. Si  $\omega$  est majeure,  $I_{\omega}$  admet le développement asymptotique complet,

$$I_{\omega} \underset{n \to +\infty}{\approx} \frac{\rho \, \omega^{-n} e^{n\rho}}{\sqrt{2\pi} \sqrt{n\rho}} \exp\left[\frac{\ln^2 \rho}{2 \ln B} + \left(\ell + \kappa - \frac{\lambda_{\alpha}}{\ln B}\right) \ln \rho + A_{\omega}\right] \sum_{k=0}^{+\infty} \frac{1}{(n\rho)^{\frac{k}{2}}} \frac{(2k)!}{2^k k!} \chi_{2k,\omega}(v).$$

Dans cette expression, les  $\chi_{2k,\omega}(v)$  sont des fonctions analytiques et 1-périodiques, la variable v vaut

$$v = \frac{\ln \rho}{\varphi(a) \ln B}.$$

De plus le premier terme de la série est donné par

$$\chi_{0,\omega}(v) = \exp\left[P_{\omega}\left(\frac{\ln\rho}{\varphi(a)\ln B}\right)\right],$$

où  $P_{\omega}(v)$  est défini dans la proposition 58 page 180.

 $Si \omega \ est \ mineure, \ I_{\omega} \ est \ un \ O \ de$ 

$$\frac{\rho \,\omega^{-n} e^{n\rho}}{2\pi} \exp\left[-\frac{\lambda_{\alpha}}{\ln B} \ln \rho + A_{\omega}\right]$$

et la constante impliquée par le O ne dépend que de  $\alpha$ .

DÉMONSTRATION. Le remplacement de  $f(\omega e^{-\rho}e^{i\theta})$  par son développement, suivi du changement de variables  $\theta=\rho u$ , donne

$$I_{\omega} = leader(\omega)J_{\omega}$$

avec

$$leader(\omega) = \frac{\rho \, \omega^{-n} e^{n\rho}}{2\pi} \exp\left[\frac{\ln^2 \rho}{2 \ln B} + \left(\ell + \kappa - \frac{\lambda_\alpha}{\ln B}\right) \ln \rho + A_\omega\right]$$

et

$$\int_{-\pi/N\rho}^{\pi/N\rho} \exp\left[\frac{\ln^2(1-iu)}{2\ln B} + \left(\ell - n\rho - \frac{\lambda_{\alpha}}{\ln B}\right)\ln(1-iu) - in\rho u + \tilde{P}_{\omega}(\rho(1-iu)) + Q_{\omega}(\rho(1-iu))\right] du.$$

#### CHAPITRE 8. VARIATIONS CYCLOTOMIQUES

Le coefficient de ln(1 − iu) a ´et´e simplifi´e en tenant compte de l'´equation v´erifi´ee par ρ. Nous introduisons <sup>1</sup> et <sup>2</sup> tels que

$$\epsilon_{1,2} \underset{n \to +\infty}{\sim} \frac{1}{\ln^r n}$$

avec

$$\frac{1}{3} < r < \frac{1}{2}.$$

Le choix de <sup>1</sup> et <sup>2</sup> sera pr´ecis´e un peu plus loin. La contribution essentielle provient de

$$K_{\omega} = \int_{-\epsilon_1}^{\epsilon_2} \exp\left[\frac{\ln^2(1-iu)}{2\ln B} + \left(\ell - n\rho - \frac{\lambda_{\alpha}}{\ln B}\right)\ln(1-iu) - in\rho u + \tilde{P}_{\omega}(\rho(1-iu))\right] du.$$

Nous notons

$$v = \frac{\ln \rho}{\varphi(a) \, \ln B}.$$

La fonction

$$\nu : u \longmapsto \frac{\ln^2(1-iu)}{2\ln B} + \left(\ell - \frac{\lambda_\alpha}{\ln B}\right) \ln(1-iu) + P_\omega \left(v + \frac{\ln(1-iu)}{\varphi(a)\ln B}\right)$$

est analytique dans le disque unit´e : |u| < 1. De plus comme fonction de v elle admet la p´eriode 1. L'´egalit´e

$$\frac{w^2}{2} = \ln(1 - iu) + iu$$

d´efinit u comme fonction analytique de w au voisinage de 0, une fois lev´ee l'ambigu¨ıt´e de la racine carr´ee :

$$w = u + \frac{2}{3}iu^2 - \frac{1}{2}u^3 - \frac{2}{5}iu^4 + \frac{1}{3}u^5 + \frac{2}{7}iu^6 + \cdots,$$

$$u = w - \frac{i}{3}w^2 - \frac{1}{36}w^3 - \frac{i}{720}w^4 + \frac{1}{4320}w^5 + \cdots$$

Ceci est valable dans un disque centr´e en u = 0 et pour n un peu grand tout le segment d'int´egration est dans ce disque. Nous proc´edons au changement de variables qui fait passer de u `a w et nous d´eveloppons l'int´egrande en s´erie enti`ere, ce qui donne

$$K_{\omega} = \int_{\gamma} \exp\left(-n\rho \frac{w^2}{2}\right) \sum_{n=0}^{+\infty} \chi_{n,\omega}(v) w^n dw.$$

Les χn,ω sont p´eriodiques de p´eriode 1 et satisfont `a une in´egalit´e de la forme

$$|\chi_{n,\omega}(v)| \le c^{n+1}.$$

De plus γ est l'arc image du segment [−1, 2] dans le changement de variables. Il est tangent `a l'axe r´eel en 0 et d'allure ordinaire. Si −η<sup>1</sup> et η<sup>2</sup> sont ses deux extr´emit´es, nous choisissons <sup>1</sup> et <sup>2</sup> pour que

$$\mathfrak{Re}(\eta_1) = \mathfrak{Re}(\eta_2) = \epsilon \underset{n \to +\infty}{\sim} \frac{1}{\ln^r n}.$$

Comme l'int´egrande est analytique, nous rempla¸cons l'arc γ par les trois segments [−η1, −], [−, ], [, η2]. L'application de la m´ethode de Laplace `a l'int´egrale sur [−, ] fournit le d´eveloppement asymptotique

$$\sum_{k=0}^{+\infty} \frac{\sqrt{2\pi}}{(n\rho)^{\frac{k+1}{2}}} \frac{(2k)!}{2^k k!} \chi_{2k,\omega}(v)$$

et en particulier l'´equivalent

$$\sqrt{\frac{2\pi}{n\rho}}\chi_{0,\omega}(v) = \sqrt{\frac{2\pi}{n\rho}} \exp\left[P_{\omega}\left(\frac{\ln\rho}{\varphi(a)\ln B}\right)\right].$$

Les intégrales  $\int_{-\eta_1}^{-\epsilon} \operatorname{et} \int_{\epsilon}^{\eta_2} \operatorname{sont} \operatorname{des} O\left(\exp\left[-n\rho\frac{\epsilon^2}{2}\right]\epsilon^2\right)$  et sont exponentiellement négligeables. Il reste les queues  $\int_{-\pi/N\rho}^{-\epsilon_1} \operatorname{et} \int_{\epsilon_2}^{\pi/N\rho}$ . Nous majorons brutalement par un

$$C \int_{\epsilon_i}^1 \exp\left[-\frac{n\rho}{2}\ln(1+u^2)\right] du \le C \exp\left[-\frac{n\rho}{2}\ln(1+\epsilon_i^2)\right]$$

et ceci est exponentiellement petit.

Il faut encore justifier le fait d'avoir évacué le  $Q_{\omega}$ . Cette fonction  $Q_{\omega}$  est analytique au voisinage de l'origine et nulle en 0. Ceci permet de majorer le module de  $Q_{\omega}(\rho - i\theta)$  par une constante fois  $\rho$  et d'encadrer l'expression par un  $(1 + O(\rho))$  fois la même expression débarrassée de  $Q_{\omega}$ . Comme  $\rho$  est exponentiellement petit, nous pouvons négliger cette correction.

Finalement nous avons obtenu, si  $\omega$  est majeure

$$I_{\omega} \underset{n \to +\infty}{\approx} \frac{\rho \, \omega^{-n} e^{n\rho}}{\sqrt{2\pi} \sqrt{n\rho}} \exp\left[\frac{\ln^2 \rho}{2 \ln B} + \left(\ell + \kappa - \frac{\lambda_{\alpha}}{\ln B}\right) \ln \rho + A_{\omega}\right] \sum_{k=0}^{+\infty} \frac{1}{(n\rho)^{\frac{k}{2}}} \frac{(2k)!}{2^k k!} \chi_{2k,\omega}(v).$$

Il reste les racines mineures. Par les mêmes changements de variables que dans le cas précédent, nous arrivons à l'égalité

$$I_{\omega} = leader(\omega)J_{\omega}$$

avec

$$leader(\omega) = \frac{\rho \, \omega^{-n} e^{n\rho}}{2\pi} \exp \left[ -\frac{\lambda_{\alpha}}{\ln B} \ln \rho + A_{\omega} \right]$$

et

$$J_{\omega} = \int_{-\pi/N\rho}^{\pi/N\rho} \exp\left[-\frac{\lambda_{\alpha}}{\ln B} \ln(1-iu) + \tilde{P}_{\omega}(\rho(1-iu)) + Q_{\omega}(\rho(1-iu))\right] du.$$

Comme l'intervalle d'intégration est borné et les fonctions sont bornées sur cette intervalle, il n'est pas difficile de constater que  $J_{\omega}$  est borné par une constante qui ne dépend que de  $\alpha$ .

#### <span id="page-204-0"></span>8.4 Collecte

Nous avons obtenu pour chacune des racines  $aB^L$ -ième de l'unité,  $\omega$ , un développement asymptotique de  $I_{\omega}$ . Il faut maintenant sommer ces différentes contributions. Les plus importantes sont celles qui proviennent des racines primitives a-ième de l'unité. D'après la proposition 59 page 199, l'apport d'une telle racine  $\Omega$  est évalué par le premier terme du développement asymptotique,

$$I_{\Omega} \underset{n \to +\infty}{\sim} \frac{\Omega^{-n}}{\sqrt{2\pi}} \exp \left[ \frac{\ln^2 \rho}{2 \ln B} + \left( 1 + \kappa - \frac{\lambda_{\Omega}}{\ln B} \right) \ln \rho + n\rho + \frac{1}{2} \ln n\rho + A_{\Omega} + P_{\Omega} \left( \frac{\ln \rho}{\varphi(a) \ln B} \right) \right].$$

Notre joker consiste à adapter l'angle d'ouverture  $\theta_0$  des onglets, que nous avons utilisé dans la méthode du col, aux propriétés arithmétiques de a et B.

Pour comparer les différents  $I_{\omega}$ , il faut évaluer d'abord les sommes

$$\Sigma_{\omega} = \sum_{d|a} \mu(a/d) \sigma_{\omega^d}(1).$$

Rappelons que  $\sigma_{\omega}(s)$  a été défini page 181 par

$$\sigma_{\omega}(s) = \sum_{0 \le k \le \ell} \frac{1}{B^{\ell - k} m} \sum_{j=1}^{B^{\ell - k} a} \omega^{B^k j} \zeta\left(s, \frac{j}{B^{\ell - k} m}\right).$$

#### CHAPITRE 8. VARIATIONS CYCLOTOMIQUES

L'approximation utilise les sommes

$$S_{N,\omega} = \sum_{j=1}^{N} \omega^{j} \psi\left(\frac{j}{N}\right)$$

où  $\omega$  est une racine N-ième de l'unité et  $\psi$  est la dérivée logarithmique de la fonction  $\Gamma$ . Il est bien connu [71, p. 240] que

$$S_{N,1} = -N(\ln N + \gamma)$$

et nous voulons un résultat similaire pour les  $\omega \neq 1$ .

Lemme 19. Soit  $\omega = \exp(2i\pi\nu/N)$  une racine N-ième de l'unité différente de 1. Alors pour N grand, nous avons

$$\mathfrak{Re}\sum_{j=1}^{N}\omega^{j}\psi\left(\frac{j}{N}\right)=N\ln\left|2\sin\frac{\pi\nu}{N}\right|+O(N),$$

et la constante impliquée par le O est indépendante de  $\nu$ .

DÉMONSTRATION. Le point de départ est [71, p. 241]

$$\psi(z) = -\frac{1}{z} - \gamma + \theta(z)$$

avec

$$\theta(z) = \sum_{m=1}^{+\infty} \left( \frac{1}{m} - \frac{1}{m+z} \right) = z \sum_{m=1}^{+\infty} \frac{1}{m(m+z)}.$$

La somme

$$\sum_{j=1}^{N} \frac{\omega^{j}}{j} = \ln(1 - \omega)^{-1} - \sum_{j=N+1}^{+\infty} \frac{\omega^{j}}{j}$$

est d'abord évaluée en sommant par parties,

$$\sum_{j=1}^{N} \frac{\omega^{j}}{j} = \ln(1 - \omega)^{-1} - \sum_{j=N+1}^{+\infty} \sigma_{j} \left(\frac{1}{j} - \frac{1}{j+1}\right)$$

avec

$$\sigma_j = \sum_{i=1}^j \omega^i.$$

Le fait que  $\sigma_j$  soit borné par  $2/|\omega-1|$  donne

$$\sum_{j=1}^{N} \frac{\omega^{j}}{j} = -\ln\left|2\sin\frac{\pi\nu}{N}\right| + i\frac{\pi\nu}{N} + \frac{1}{\sin\pi\nu/N} O\left(\frac{1}{N}\right).$$

Ensuite la formule d'Euler-Maclaurin permet de transformer

$$\sum_{j=1}^{N} \omega^{j} \theta(j/N) = \sum_{j=1}^{N} \exp\left(2i\pi\nu \frac{j}{N}\right) \theta\left(\frac{j}{N}\right)$$

en

$$\sum_{j=1}^{N} \omega^{j} \theta(j/N) = N \int_{0}^{1} e^{2i\pi\nu t} \theta(t) dt + \frac{1}{2} + O\left(\frac{1}{N}\right).$$

Finalement

$$\sum_{j=1}^{N} \omega^{j} \psi\left(\frac{j}{N}\right) = N \ln\left|2\sin\frac{\pi\nu}{N}\right| - i\pi\nu + \frac{1}{\sin\pi\nu/N}O(1) + N \int_{0}^{1} e^{2i\pi\nu t} \theta(t) dt + \frac{1}{2} + O\left(\frac{1}{N}\right).$$

Nous remarquons que les O ne dépendent pas de  $\nu$  et une majoration brutale fournit

$$\sum_{j=1}^{N} \omega^{j} \psi\left(\frac{j}{N}\right) = N \ln\left|2\sin\frac{\pi\nu}{N}\right| + O(N).$$

Encore une fois la constante du O ne dépend pas de  $\nu$ .

Lemme 20. Soit  $\omega$  une racine  $aB^{\ell}$ -ième de l'unité, où comme d'habitude  $\ell$  a la valeur minimale, alors

$$\Sigma_{\omega} = \sum_{d|a} \mu(a/d) \sigma_{\omega^d}(1)$$

est compris entre un  $O(\ell)$  et  $\ell^2 \frac{\ln B}{2} + O(\ell)$ . De plus les constantes qui interviennent dans les O sont indépendantes de  $\omega$  et  $\ell$ .

DÉMONSTRATION. En explicitant les  $\sigma_{\omega^d}(1)$ , nous obtenons l'expression

$$-\Sigma_{\omega} = \sum_{0 \le k \le \ell} \sum_{d|a} \mu(a/d) \frac{1}{B^{\ell-k}a/d} \sum_{j=1}^{B^{\ell-k}a/d} \omega^{B^k j d} \psi\left(\frac{j}{B^{\ell-k}a/d}\right).$$

La somme, correspondant à k=0, vaut

$$\sum_{d|a} \mu(a/d) \frac{1}{B^{\ell-k}a/d} \sum_{j=1}^{B^{\ell-k}a/d} \omega^{B^k j d} \psi\left(\frac{j}{B^{\ell-k}a/d}\right).$$

Le lemme précédent appliqué avec  $N=aB^{\ell}$  et  $\omega=\exp\left(2i\pi\nu/aB^{\ell}\right)$ , où l'entier  $\nu$  est premier avec B, fait apparaître deux termes. Le terme complémentaire O(N) fournit seulement un O(1), puisque nous divisons par N. Quant à l'autre terme, il vaut

$$\sum_{d|a} \mu(a/d) \ln \left| 2 \sin \frac{\pi \nu}{B^{\ell} a/d} \right|$$

et nous reconnaissons dans cette expression  $\ln |\Phi_a(\omega)|$ . Ceci peut surprendre un instant mais est tout à fait normal : l'aller retour par la transformation de Mellin redonne ces termes intacts, même s'ils ont été un instant noyés dans les calculs. Evidemment le module de  $\Phi_a(z)$  est majoré sur le cercle unité et le problème est de donner une minoration valable en les racines  $aB^{\ell}$  de l'unité qui ne sont pas des racines primitives a-ièmes de l'unité. Nous introduisons la fonction  $\pi$ -périodique

$$g_a(t) = \sum_{d|a} \mu(a/d) \ln|\sin(dt)|.$$

Elle est monotone par morceaux car sa dérivée est une fraction rationnelle en  $\cot t$ . Elle est bornée supérieurement comme l'est la fonction  $|\Phi_a(z)|$  sur le cercle unité, mais elle n'est pas bornée inférieurement car elle a pour limite  $-\infty$  en les  $p\pi/a$ , où p est premier avec a, et un comportement en  $\ln|\sin(at)|$  au voisinage de ces points (cf. figure 8.6).

#### CHAPITRE 8. VARIATIONS CYCLOTOMIQUES

La fonction  $\sum_{0 \le k < \ell} \ln \left| \Phi_a(z^{B^k}) \right|$  est bornée supérieurement sur

le cercle unité et a pour limite  $-\infty$  en les racines de l'unité d'argument  $p\pi/aB^j$ , où p est premier avec a et  $0 \le j < \ell$ . On le constate ici pour a=3, B=2 et  $\ell=3$ .

Ainsi le terme  $-\Sigma_{\omega}$  vaut à un  $O(\ell)$  près

<span id="page-207-0"></span>
$$\sum_{0 \le k < \ell} \ln \left| \Phi_a(\omega^{B^k}) \right| = \sum_{0 \le k < \ell} g_a(B^k t),$$

avec  $t = \pi \nu / a B^{\ell}$ . Cette dernière fonction est  $\pi$ -périodique, bornée supérieurement par un  $O(\ell)$  et a pour limite  $-\infty$  en les  $p\pi/aB^{j}$ , où p est premier avec a et  $0 \leq j < \ell$ . Les plus petites valeurs que peut donner  $\omega$  correspondent donc aux points

$$\frac{\pi\nu}{aB^\ell} = \frac{p\pi}{aB^j} \pm \frac{\pi}{aB^\ell}$$

et en reportant nous obtenons à un  $O(\ell)$  près la valeur

$$\sum_{j < k < \ell} \ln \left| \sin \frac{\pi}{B^{\ell - k}} \right| = -j^2 \frac{\ln B}{2} + O(\ell).$$

Dans le cas le pire le terme  $\Sigma_{\omega}$  vaut donc

$$\Sigma_{\omega} = \ell^2 \frac{\ln B}{2} + O(\ell).$$

Il faut remarquer que tous les O utilisent des constantes indépendantes de  $\omega$ .

Nous arrivons enfin à l'apothéose.

**Proposition 60.** A un terme exponentiellement petit près, le coefficient de  $z^n$  dans

$$f(z) = \prod_{k \ge 0} \frac{1}{\Phi_a(z^{B^k})}$$

est la somme des  $I_{\Omega}$ , où  $\Omega$  décrit l'ensemble des racines primitives a-ièmes de l'unité.

Demonstration ´ . Si ω est une racine majeure qui n'est pas une racine primitive a-i`eme de l'unit´e, nous comparons I<sup>ω</sup> et I<sup>α</sup> o`u, comme d'habitude, α = ω B` est primitive a-i`eme. Le rapport vaut

$$\frac{I_{\omega}}{I_{\alpha}} \mathop{\sim}_{n \to +\infty} \left(\frac{\omega}{\alpha}\right)^{-n} \exp\left[\ell \ln \rho + A_{\omega} - A_{\alpha} + P_{\omega}(v) - P_{\alpha}(v)\right]$$

en notant v = ln ρ ϕ(a) ln B . Comme Pω(v) est born´ee ind´ependamment de `, on peut n´egliger les P. D'autre part la diff´erence A<sup>ω</sup> − A<sup>α</sup> vaut

$$A_{\omega} - A_{\alpha} = \ell \ln a + \ell(\ell - 1) \frac{\ln B}{2} - \ell \lambda_{\alpha} + \Sigma_{\omega}.$$

Dans le cas le pire, nous avons Σ<sup>ω</sup> = ` 2 ln B 2 et le nombres de racines `a prendre en compte est moindre que B` . En faisant preuve d'un pessimisme excessif, le terme dans l'exponentielle est donc un binˆome du second degr´e,

$$\ell^2 \frac{\ln B}{2} + \ell \ln \rho + \ell \ln a + \ell(\ell - 1) \frac{\ln B}{2} - \ell \lambda_\alpha + O(\ell) + \ell \ln B,$$

qui s'´ecrit encore

$$\ell^2 \ln B + \ell \left( \ln \rho + \ln a + \frac{\ln B}{2} - \lambda_{\alpha} \right) + O(\ell).$$

Il faut ´etudier ce binˆome sur l'intervalle [1, L]. En 1, il vaut environ ln ρ. Ensuite sa partie r´eelle d´ecroˆıt et atteint son minimum vers − ln ρ /2, puis croˆıt jusqu'`a L, o`u elle vaut

$$L\left(L\ln B + \ln \rho + \ln a + \frac{\ln B}{2} - \lambda_{\alpha} + O(1)\right),$$

c'est-`a-dire

$$L\left(\ln(2\pi\,\cos\theta_0) + \delta + \frac{\ln B}{2} - \lambda_\alpha + O(1)\right)$$

avec

$$L = -\frac{\ln \rho}{\ln B} - \frac{\ln a}{\ln B} + \frac{\ln (2\pi \cos \theta_0)}{\ln B} + \delta.$$

Nous prenons θ<sup>0</sup> assez proche de π/2 pour assurer que le terme compris dans la parenth`ese a une partie r´eelle strictement n´egative et ceci garantit que notre binˆome tend vers −∞ pour ` = L et a fortiori pour tous les ` de l'intervalle [1, L].

Si ω est une racine mineure, nous comparons I<sup>ω</sup> avec IΩ, o`u Ω est une racine primitive d'ordre a. Le rapport est

$$\frac{I_{\omega}}{I_{\Omega}} \underset{n \to +\infty}{=} O(1) \exp \left[ -\frac{\ln^2 \rho}{2 \ln B} + O(\ln \rho) + A_{\omega} - A_{\Omega} \right].$$

Le A<sup>ω</sup> comporte un terme du premier degr´e en ` et Σ<sup>ω</sup> qui est au pire un ` 2 ln B /2, d'o`u un quotient qui s'´ecrit

$$O(1) \exp \left[ \ell^2 \frac{\ln B}{2} + O(\ell) - \frac{\ln^2 \rho}{2 \ln B} + O(\ln \rho) \right].$$

Il apparait encore un trinˆome, qui en 0 vaut −ln<sup>2</sup> ρ/2 ln B et a donc une partie r´eelle fortement n´egative, alors que son coefficient dominant est positif. Sur l'intervalle [1, L], la partie r´eelle atteint donc sa plus grande valeur en L et cette valeur est

$$L^{2} \frac{\ln B}{2} - \frac{\ln^{2} \rho}{2 \ln B} + O(L) + O(\ln \rho),$$

c'est-`a-dire

$$\frac{\ln B}{2} \left( L - \frac{\ln \rho}{2 \ln B} \right) \left( L + \frac{\ln \rho}{2 \ln B} \right) + O(\ln \rho).$$

#### CHAPITRE 8. VARIATIONS CYCLOTOMIQUES

En exprimant L, cela vaut

$$\frac{1}{2}\left(L - \frac{\ln \rho}{2 \ln B}\right) \left(-\ln a + \ln \cos \theta_0 + \delta\right) + O(\ln \rho)$$

ou encore

$$-\frac{3}{4}\frac{\ln\rho}{\ln B}\left(\ln\cos\theta_0 + O(1)\right).$$

A nouveau si nous choisissons θ<sup>0</sup> suffisamment proche de π/2, le terme entre parenth`eses a une partie r´eelle strictement n´egative et nous avons une valeur qui tend vers −∞.

La proposition pr´ec´edente donne le th´eor`eme [34](#page-178-1) qui fait l'objet de ce chapitre. En effet les seuls termes utiles sont les I<sup>Ω</sup> avec Ω racine primitive d'ordre a, puisqu'un terme exponentiellement petit est n´egligeable devant tous les termes des d´eveloppements que nous avons obtenus. En additionnant les IΩ, nous obtenons

$$[z^n] \prod_{k=0}^{+\infty} \frac{1}{\Phi_a(z^{B^k})} \underset{n \to +\infty}{\approx} \sum_{\Omega} \frac{\Omega^{-n}}{\sqrt{2\pi}} \exp\left[\frac{\ln^2 \rho}{2 \ln B} + \left(\kappa - \frac{\lambda_{\Omega}}{\ln B}\right) \ln \rho + n\rho + \frac{1}{2} \ln n\rho + A_{\Omega}\right]$$
$$\times \sum_{k=0}^{+\infty} \frac{1}{(n\rho)^{\frac{k}{2}}} \frac{(2k)!}{2^k k!} \chi_{2k,\Omega}(v).$$

avec v = ln ρ ϕ(a) ln B . En regroupant les contributions des diff´erents Ω, ceci s'´ecrit encore

$$[z^n] \prod_{k=0}^{+\infty} \frac{1}{\Phi_a(z^{B^k})} \underset{n \to +\infty}{\approx} \exp\left[\frac{\ln^2 \rho}{2 \ln B} + (1+\kappa) \ln \rho + n\rho + \frac{1}{2} \ln n\rho\right] \sum_{k=0}^{+\infty} \frac{1}{(n\rho)^{\frac{k}{2}}} \varpi_k(v)$$

avec en particulier

$$\varpi_0(v) = \sum_{\Omega} \Omega^{-n} \exp\left[-\varphi(a)\lambda_{\Omega}v + A_{\Omega} + P_{\Omega}(v)\right].$$

C'est cette derni`ere formule que nous avons utilis´ee pour donner un ´equivalent dans le cas a = 3, B = 2.

## Au plaisir des yeux

Nous avons rencontr´e de nombreuses suites mahl´eriennes, dont certaines ont ´et´e illustr´ees dans le cours du texte. Nous rassemblons dans ce chapitre quelques exemples, classiques ou in´edits suivant les cas. Leur int´erˆet est d'abord de nous ´etonner par leur aspect inhabituel et ensuite de faire naˆıtre des questions naturelles.

Pour ne pas alourdir l'expression nous n'avons pas toujours explicitement d´ecrit les suites dont nous tra¸cons les graphes. Cependant les titres de ceux-ci font facilement voir de quoi il s'agit car nous avons respect´e la terminologie suivante. Le suffixe normal indique que l'on a normalis´e la suite, g´en´eralement en la divisant par son comportement dominant. Le pr´efixe sum signifie que l'on a somm´e une fois et a contrario le pr´efixe diff correspond `a la suite des diff´erences.

Figure 8.7 La suite ν(n).

La suite ν(n) du nombre de 1 dans l'´ecriture binaire d'un entier (cf. figure nu) est le prototype des suites B-r´eguli`eres. L'application de l'op´erateur de sommation r´egularise la suite et fait apparaˆıtre son comportement en n ln n (cf. sumnu). Plus on applique cet op´erateur et plus la suite obtenue est lisse (sum2nu). Le graphique sumnormal de la figure [8.8](#page-214-0) montre la fonction p´eriodique F associ´ee `a ν(n) par l'estimation de Delange,

$$\frac{1}{N} \sum_{n=0}^{N-1} \nu(n) = \frac{1}{2} \ln_2 N + F(\ln_2 N).$$

<span id="page-214-0"></span>Figure 8.8 Son comportement normalis´e et ses diff´erences.

Les diff´erences de la suite ν(n) (graphique diffnu) sont directement li´ees `a la valuation dyadique puisque

$$\Delta\nu(2\,n) = 1, \quad \Delta\nu(2\,n-1) = -v_2(n).$$

On pourrait penser qu'en it´erant l'op´erateur de diff´erence sur une suite r´eguli`ere, on finit par obtenir une suite automatique. Il n'en est rien et les diff´erences k-i`emes de la suite ν(n) ont un comportement en 2<sup>k</sup> ln n (diff2nu, diff3nu).

Figure 8.9 Un avatar de la suite de Thue-Morse.

La suite de Thue-Morse, qui donne la parit´e du nombre de 1 dans la repr´esentation binaire d'un entier, est le prototype des suites automatiques. Elle a donn´e lieu `a de nombreuses ´etudes et g´en´eralisations. On voit ici le graphe de la suite F(n) du nombre de facteurs, c'est-`a-dire de motifs, de cette suite. Il est r´eunion de segments de pente alternativement 2 et 4 d'apr`es l'expression explicite [\[25,](#page-229-14) p. 340],

$$F(n) = \begin{cases} 2n - 2 + 2^{\lambda(n)} & \text{si } n > 3 \cdot 2^{\lambda(n) - 2} + 1, \\ 4n - 4 - 2^{\lambda(n) - 1} & \text{sinon.} \end{cases}$$

La p´eriodicit´e s'impose naturellement dans ce cas et le dessin annexe, o`u l'on a divis´e la suite par son comportement dominant n, la met bien en valeur.

Figure 8.10 La suite de Newman-Coquet.

La suite de Coquet associe `a un entier n, la parit´e (−1)ν(n) du nombre de 1 dans la repr´esentation binaire de n. C'est donc une variante de la suite de la suite de Thue- Morse et elle a attir´e l'attention parce que les 1 y dominent, alors qu'en moyenne ils apparaissent autant que les −1. On le constate dans son d´ebut, o`u l'on n'a gard´e que les signes,

+ + + + + + + − + + + + + + − + + + + + + + + − + + .

Cette impression renforc´ee par la figure sumcoquet est confirm´ee par l'analyse puisque

$$\sum_{k < n} (-1)^{\nu(k)} = n^{\ln_4 3} \psi(\ln_4 n) + O(1),$$

o`u ψ est continue 1-p´eriodique [\[34\]](#page-229-22), comme on le voit dans la figure sumcoquet normal.

Figure 8.11 Miroir et suite de Van der Corput.

Le miroir et la suite de Van der Corput sont deux visions du mˆeme objet. Pour le premier on associe `a l'entier n la valeur de son ´ecriture binaire retourn´ee. Pour la seconde on fait glisser cette ´ecriture invers´ee derri`ere la virgule. Autrement dit on divise par 2λ(n) qui est le comportement dominant du miroir. On pourrait aussi bien utiliser n comme comportement dominant, mais comme on le voit sur la figure miroirnormal ceci structure artificiellement le graphe par des branches d'hyperboles li´ees au quotient 2λ(n)/n et non au miroir lui-mˆeme. D'autre part la fonction sommatoire du miroir a un comportement dominant en n 2 (le rayon spectral est 4 avec une multiplicit´e ´egale `a 1) et en divisant par cette quantit´e, la fonction p´eriodique attendue apparaˆıt. Cependant on peut ici aussi utiliser 4λ(n) comme comportement dominant et la fonction p´eriodique a alors une apparence plus simple car son graphe est r´eunion de segments (cf. summiroirnormal). Ceci pose un probl`eme usuel dans l'asymptotique des suites mahl´eriennes : vaut-il mieux utiliser les fonctions classiques comme n ou les fonctions li´ees `a l'´ecriture en base B comme λ(n) ?

Figure 8.12 La suite de Cantor.

La suite d´efinie par ses deux premiers termes 0 et 1, le fait d'ˆetre strictement croissante et de ne pas contenir de progression arithm´etique,

0, 1, 3, 4, 9, 10, 12, 13, 27, 28, 30, 31, 36, 37, 39, 40, 81, 82, 84, 85, 90,

est 2-r´eguli`ere. Il est naturel de se demander si les sauts d'un terme au suivant

$$1, 2, 1, 5, 1, 2, 1, 14, 1, 2, 1, 5, 1, 2, 1, 41, 1, 2, 1, 5, 1,$$

restent born´es. Mais en multipliant la suite par 2, on obtient l'ensemble des entiers dont l'´ecriture en base 3 ne comporte pas le chiffre 1, ce qui fait sentir, par comparaison avec l'ensemble de Cantor, que les sauts ont une taille arbitrairement grande. D'ailleurs la s´erie g´en´eratrice des diff´erences a pour expression explicite

$$\delta(z) = \sum_{k \ge 0} \frac{3^k z^{2^k}}{1 + z^{2^k}}$$

et les diff´erences ont un comportement en n ln<sup>2</sup> 3 .

 $FIGURE~8.13 \\ Suites~B-régulières~affines~par~morceaux.$ 

À l'occasion on rencontre des suites B-régulières, que l'on peut qualifier d'affines par morceaux. On a figuré ici la suite de Josephus et la suite de Reingold et Supowit apparue dans l'étude de l'appariement euclidien. Pour fabriquer de telles suites, il suffit d'utiliser la série caractéristique d'un langage rationnel de densité nulle, que l'on somme deux fois. Pour varier un peu, on remplace cette série caractéristique par son produit de Hadamard avec une série B-régulière arbitraire.

Ce phénomène semble toutefois assez superficiel. En effet si l'on généralise la récurrence de Reingold et Supowit sous la forme

$$u_{4n} = a_0(u_{2n+1} + u_{2n-1}) + 1,$$
  $u_{4n+2} = a_2(u_{2n+1} + u_{2n+1}) + 1,$   $u_{4n+1} = a_1(u_{2n+1} + u_{2n}),$   $u_{4n+3} = a_3(u_{2n+2} + u_{2n+1}),$ 

avec  $u_0 = u_1 = 0$ ,  $u_2 = 1$  et  $u_3 = a_3$ , on voit que quand tous les  $a_r$  sont égaux à un réel a, on a encore une suite affine par morceaux avec un comportement en  $n^{1+\ln_2 a}$ . Si  $a_0$  et  $a_2$  d'une part et  $a_1$  et  $a_3$  d'autre part sont égaux, les parties paires et impaires ont souvent des comportements similaires, que l'on pourrait qualifier de continus. Par contre dans le cas général on assiste à un éclatement complet.

Figure 8.14 Promenade sur un hypercube.

La recherche du plus court chemin entre deux points d'un hypercube fait consid´erer la suite (wn) d´efinie par w<sup>0</sup> = 0, w<sup>n</sup> = 1 si n = 2<sup>k</sup> et w<sup>n</sup> = 1 + min(wn−<sup>2</sup> <sup>k</sup> , w<sup>2</sup> <sup>k</sup>+1−n ) si 2<sup>k</sup> < n < 2 k+1 . La fonction sommatoire de (wn) est 2-r´eguli`ere de rang 7 avec un rayon spectral ρ = 2 et une multiplicit´e τ = 2. Nous attendons un comportement dominant en n ln n et en divisant par ce terme nous obtenons une suite p´eriodique en ln n.

Figure 8.15 De Pythagore `a Mahler (premier tableau).

Les produits infinis mahl´eriens d´efinis par des polynˆomes dont les racines sont de module 1 sans ˆetre des racines de l'unit´e n'ont pas encore ´et´e ´etudi´es. On obtient des exemples simples en associant `a un triplet pythagoricien (a, b, c) le polynˆome p(z) dont les racines sont les deux nombres (a ± ib)/c et le produit

$$\prod_{k \ge 0} \frac{1}{p(z^{2^k})} = \prod_{k \ge 0} \frac{1}{1 - 2z^{2^k}\cos\vartheta + z^{2 \cdot 2^k}},$$

o`u cos ϑ = a/c. On a pris ici le triplet de base a = 3, b = 4, c = 5. La suite obtenue a des variations violentes mais la fonction sommatoire de celle-ci est d´ej`a plus lisse et fait voir la p´eriodicit´e attendue en ln n.

 $\label{eq:figure 8.16}$  De Pythagore à Mahler (deuxième tableau).

L'exemple précédent, modifié par l'échange de a et b, présente un aspect tout différent. La périodicité en  $\ln n$  apparaît sans qu'il soit besoin de sommer, mais les variations sont encore plus prononcées.

Figure 8.17 De Pythagore `a Mahler (troisi`eme tableau).

Le triplet a = 5, b = 12, c = 13 am`ene un comportement particuli`erement chaotique puisque deux sommations sont n´ecessaires pour obtenir un graphique disons continu.

Figure 8.18 De Pythagore `a Mahler (dernier tableau).

Ici le triplet utilis´e est a = 12, b = 5, c = 13. Nous obtenons une croissance violente de type exponentiel et par ailleurs un aspect assez lisse. Le point frappant de ces exemples est la vari´et´e des comportements, born´e, logarithmique ou exponentiel, qui sont li´es `a la nature arithm´etique de l'irrationnel ϑ/π.

FIGURE 8.19 Les partitions binaires.

La suite  $(b_n)$  du nombre de partitions binaires d'une entier a un logarithme qui se comporte en  $\ln^2 n$  comme on le voit sur la figure logbinarypartition. Elle recèle aussi une fonction périodique en  $\ln n$ , qui est plus difficile à sentir. En effet dans l'échelle du problème les termes négligeables sont en  $\ln^2(\ln n)/\ln n$ , ce qui reste numériquement assez grand et il ne suffit pas de soustraire le comportement dominant en  $\ln^2 n$  et  $\ln n$  obtenu par l'analyse pour voir apparaître une fonction périodique, dont l'amplitude est très faible car elle est liée aux valeurs de la fonction  $\Gamma$  sur l'axe imaginaire. Pour contourner cette difficulté, on peut d'abord considérer le rapport  $b_{2n}/b_n$ , ce qui fait disparaitre le comportement en  $\ln^2 n$  du logarithme de  $b_n$ , puis le birapport  $\rho_n = b_n b_{4n}/b_{2n}^2$  qui élimine aussi le terme en  $\ln n$ . Il ne reste plus qu'à jouer sur un décalage de phase en considérant  $(\rho_{6n} - 1)/(\rho_{4n} - 1)$  pour faire enfin sortir un comportement périodique (cf. figure logbinarypartitionnormal).

## Prolongement

Arriv´e au terme de ce travail, nous revenons sur certains points que nous avons laiss´e dans l'ombre soit pour ne pas alourdir la pr´esentation, soit par force.

Nous avons d´evelopp´e diff´erents algorithmes de calcul, dont certains ont ´et´e r´ealis´es dans le langage Maple. Cette tˆache doit ˆetre poursuivie, en particulier pour tester les propri´et´es des suites mahl´eriennes que l'on rencontre dans la litt´erature. Le travail `a effectuer d´epasse cependant l'´ecriture routini`ere de programmes, car beaucoup de nos raisonnements utilisent des nombres alg´ebriques sur lesquels on doit faire des calculs exacts.

Les ´equations de Mahler admettent diff´erentes extensions. On peut envisager des s´eries multivari´ees avec des op´erateurs en nombre ´egal au nombre de variables ; ou bien rester dans le domaine des s´eries `a une variable mais avec plusieurs op´erateurs, ce que nous avons tr`es l´eg´erement envisag´e dans le chapitre 3. Il est aussi possible de consid´erer des ´equations mixtes, `a la fois diff´erentielles et mahl´eriennes.

Il est clair que l'on peut poursuivre l'´etude des solutions sous forme close en cherchant par exemple si une ´equation de Mahler poss`ede des solutions rationnellement d´ependantes, ce qui permettrait de lever la difficult´e apparue au chapitre 5 dans la recherche de l'´equation minimale satisfaite par une s´erie B-r´eguli`ere.

La traduction des propri´et´es des s´eries rationnelles en ind´etermin´ees non commutatives, si elle n'est pas compl`ete, ne semble pas pr´esenter de difficult´es particuli`eres et il nous semble plus int´eressant d'en montrer les applications que de l'approfondir pour l'instant. Le lien entre les s´eries B-r´eguli`eres et les s´eries mahl´eriennes nous semble plus ardu car il y a peu d'espoir de caract´eriser les ´equations mahl´eriennes dont toutes les solutions sont B-r´eguli`eres. Il n'est pas impossible que l'´equation minimale d'une telle s´erie v´erifie syst´ematiquement le crit`ere que nous avons donn´e.

L'asymptotique est certainement la partie la plus prometteuse. D'abord il reste `a traiter deux cas de notre classification et si nous entrevoyons d´ej`a certains comportements, il faudra encore quelques acrobaties pour atteindre des r´esultats complets. Il est d`es maintenant possible de fusionner certains cas ´etudi´es. A terme nous esp´erons bien pouvoir d´ecrire tous les comportements possibles. Bref nous ` tr´epignons d'impatience.

## Bibliographie

- <span id="page-228-20"></span>[1] Abramowitz, M., and Stegun, I. A. Handbook of mathematical functions with formulas, graphs, and mathematical tables, vol. 55 of National Bureau of Standards Applied Mathematics Series. For sale by the Superintendent of Documents, U.S. Government Printing Office, Washington, D.C., 1964.
- <span id="page-228-13"></span>[2] Allouche, J.-P. Somme des chiffres et transcendance. Bull. Soc. Math. France 110, 3 (1982), 279–285.
- <span id="page-228-7"></span>[3] Allouche, J.-P. Automates finis en th´eorie des nombres. Exposition. Math. 5, 3 (1987), 239–266.
- <span id="page-228-14"></span>[4] Allouche, J.-P. Sur la transcendance de la s´erie formelle Π. S´em. Th´eor. Nombres Bordeaux (2) 2, 1 (1990), 103–117.
- <span id="page-228-19"></span>[5] Allouche, J.-P., and Cohen, H. Dirichlet series and curious infinite products. Bull. London Math. Soc. 17, 6 (1985), 531–538.
- <span id="page-228-9"></span>[6] Allouche, J.-P., and Shallit, J. The ring of k-regular sequences. Theoret. Comput. Sci. 98, 2 (1992), 163–197.
- <span id="page-228-17"></span>[7] Andrews, G. E. The theory of partitions. Addison-Wesley Publishing Co., Reading, Mass.-London-Amsterdam, 1976. Encyclopedia of Mathematics and its Applications, Vol. 2.
- <span id="page-228-18"></span>[8] Apostol, T. M. Introduction to analytic number theory. Springer-Verlag, New York, 1976. Undergraduate Texts in Mathematics.
- <span id="page-228-8"></span>[9] Beauquier, J., and Thimonier, L. Prefix-free words of length n over m letters : two-sided wellbalanced parentheses and palindromes. In Combinatoire ´enum´erative (Montreal, Que., 1985/Quebec, Que., 1985), vol. 1234 of Lecture Notes in Math. Springer, Berlin, 1986, pp. 27–33.
- <span id="page-228-15"></span>[10] Becker, P.-G. k-regular power series and Mahler-type functional equations. J. Number Theory 49, 3 (1994), 269–286.
- <span id="page-228-6"></span>[11] Berlekamp, E. R. Algebraic coding theory. McGraw-Hill Book Co., New York, 1968.
- <span id="page-228-0"></span>[12] Berstel, J. Ensembles reconnaissables de nombres. In Langages alg´ebriques (Proc. First Meeting, Information Theory, Bonascre, 1973). Ecole Nat. Sup. Tech. Avanc´ees, Paris, 1978, pp. 23–84. ´
- <span id="page-228-1"></span>[13] Berstel, J., and Reutenauer, C. Les s´eries rationnelles et leurs langages. Etudes et Recherches ´ en Informatique. [Studies and Research in Computer Science]. Masson, Paris, 1984.
- <span id="page-228-4"></span>[14] Borevitch, Z. I., and Chafarevitch, I. R. Th´eorie des nombres. Traduit par Myriam et Jean-Luc Verley. Traduction faite d'apr`es l'´edition originale russe. Monographies Internationales de Math´ematiques Modernes, No. 8. Gauthier-Villars, Paris, 1967.
- <span id="page-228-5"></span>[15] Bradford, R. J., and Davenport, J. H. Effective tests for cyclotomic polynomials. In Symbolic and algebraic computation (Rome, 1988), vol. 358 of Lecture Notes in Comput. Sci. Springer, Berlin, 1989, pp. 244–251.
- <span id="page-228-12"></span>[16] Brlek, S. Enumeration of factors in the Thue-Morse word. Discrete Appl. Math. 24, 1-3 (1989), 83–96. First Montreal Conference on Combinatorics and Computer Science, 1987.
- <span id="page-228-3"></span>[17] Cartan, H. Th´eorie ´el´ementaire des fonctions analytiques d'une ou plusieurs variables complexes. Avec le concours de Reiji Takahashi. Enseignement des Sciences. Hermann, Paris, 1961.
- <span id="page-228-10"></span>[18] Christol, G., Kamae, T., Mendes France, M., and Rauzy, G. ` Suites alg´ebriques, automates et substitutions. Bull. Soc. Math. France 108, 4 (1980), 401–419.
- <span id="page-228-16"></span>[19] Churchhouse, R. F. Congruence properties of the binary partition function. Proc. Cambridge Philos. Soc. 66 (1969), 371–376.
- <span id="page-228-11"></span>[20] Cobham, A. On the base-dependence of sets of numbers recognizable by finite automata. Math. Systems Theory 3 (1969), 186–192.
- <span id="page-228-2"></span>[21] Comtet, L. Analyse combinatoire. Tomes I, II, vol. 5 of Collection SUP : "Le Math´ematicien", 4. Presses Universitaires de France, Paris, 1970.

- <span id="page-229-15"></span>[22] Comtet, L. Advanced combinatorics, enlarged ed. D. Reidel Publishing Co., Dordrecht, 1974. The art of finite and infinite expansions.
- <span id="page-229-5"></span>[23] de Bruijn, N. G. On Mahler's partition problem. Nederl. Akad. Wetensch., Proc. 51 (1948), 659–669 = Indagationes Math. 10, 210–220 (1948).
- <span id="page-229-25"></span>[24] de Bruijn, N. G. Asymptotic methods in analysis, third ed. Dover Publications Inc., New York, 1981.
- <span id="page-229-14"></span>[25] de Luca, A., and Varricchio, S. Some combinatorial properties of the Thue-Morse sequence and a problem in semigroups. Theoret. Comput. Sci. 63, 3 (1989), 333–348.
- <span id="page-229-12"></span>[26] Dekking, M., Mendes France, M., and van der Poorten, A. ` Folds. Math. Intelligencer 4, 3 (1982), 130–138.
- <span id="page-229-20"></span>[27] Delange, H. Sur la fonction sommatoire de la fonction"somme des chiffres". Enseignement Math. (2) 21, 1 (1975), 31–47.
- <span id="page-229-24"></span>[28] Doetsch, G. Theorie und Andwendung der Laplace-Transformation, vol. XLVII of Die Grundlehren der mathematischen Wissenschaften in Einzeldarstellungen. Verlag von Julius Springer, 1937.
- <span id="page-229-10"></span>[29] Doubilet, P., Rota, G.-C., and Stanley, R. On the foundations of combinatorial theory. VI. The idea of generating function. In Proceedings of the Sixth Berkeley Symposium on Mathematical Statistics and Probability (Univ. California, Berkeley, Calif., 1970/1971), Vol. II : Probability theory (Berkeley, Calif., 1972), Univ. California Press, pp. 267–318.
- <span id="page-229-23"></span>[30] Dumont, J.-M., and Thomas, A. Syst`emes de num´eration et fonctions fractales relatifs aux substitutions. Theoret. Comput. Sci. 65, 2 (1989), 153–169.
- <span id="page-229-9"></span>[31] Eilenberg, S. Automata, languages, and machines. Vol. A. Academic Press [A subsidiary of Harcourt Brace Jovanovich, Publishers], New York, 1974. Pure and Applied Mathematics, Vol. 58.
- <span id="page-229-16"></span>[32] Flajolet, P. Analyse d'algorithmes de manipulation d'arbres et de fichiers. Doctorat `es sciences, Universit´e de Paris XI at Orsay, 1979.
- <span id="page-229-21"></span>[33] Flajolet, P., and Golin, M. Mellin transforms and asymptotics. The mergesort recurrence. Acta Inform. 31, 7 (1994), 673–696.
- <span id="page-229-22"></span>[34] Flajolet, P., Grabner, P., Kirschenhofer, P., Prodinger, H., and Tichy, R. F. Mellin transforms and asymptotics : digital sums. Theoret. Comput. Sci. 123, 2 (1994), 291–314.
- <span id="page-229-18"></span>[35] Flajolet, P., and Schott, R. Nonoverlapping partitions, continued fractions, Bessel functions and a divergent series. European J. Combin. 11, 5 (1990), 421–432.
- <span id="page-229-1"></span>[36] Gaudel, M.-C., Soria, M., and Froidevaux, C. Types de donn´ees et algorithmes. Vol. II, vol. 4 of Collection Didactique [Didactic Collection]. Institut National de Recherche en Informatique et en Automatique (INRIA), Rocquencourt, 1987. Recherche, tri, algorithmes sur les graphes. [Searching, sorting and graph algorithms], With an English summary.
- <span id="page-229-17"></span>[37] Goulden, I. P., and Jackson, D. M. Combinatorial enumeration. A Wiley-Interscience Publication. John Wiley & Sons Inc., New York, 1983. With a foreword by Gian-Carlo Rota, Wiley-Interscience Series in Discrete Mathematics.
- <span id="page-229-7"></span>[38] Graham, R. L., Knuth, D. E., and Patashnik, O. Concrete mathematics. Addison-Wesley Publishing Company Advanced Book Program, Reading, MA, 1989. A foundation for computer science.
- <span id="page-229-2"></span>[39] Gramain, F., Mignotte, M., and Waldschmidt, M. Valeurs alg´ebriques de fonctions analytiques. Acta Arith. 47, 2 (1986), 97–121.
- <span id="page-229-11"></span>[40] Greene, D. H., and Knuth, D. E. Mathematics for the analysis of algorithms, vol. 1 of Progress in Computer Science. Birkh¨auser Boston, Mass., 1981.
- <span id="page-229-6"></span>[41] Guibas, L. J., and Odlyzko, A. M. Periods in strings. J. Combin. Theory Ser. A 30, 1 (1981), 19–42.
- <span id="page-229-19"></span>[42] Henrici, P. Applied and computational complex analysis. Vol. 2. Wiley Interscience [John Wiley & Sons], New York, 1977. Special functions—integral transforms—asymptotics—continued fractions.
- <span id="page-229-8"></span>[43] Hwang, H.-K., and Steyeart, J.-M. On the number of heaps. Research Report LIX/RR/93/01, Ecole Polytechnique–LIX, Jan. 1993.
- <span id="page-229-0"></span>[44] Ifrah, G. Histoire universelle des chiffres. Seghers, 1981.
- <span id="page-229-13"></span>[45] Jacob, G. Un algorithme calculant le cardinal, fini ou infini, des demi-groupes de matrices. Theoret. Comput. Sci. 5, 2 (1977/78), 183–204.
- <span id="page-229-3"></span>[46] Kubota, K. K. On a transcendance problem of K. Mahler. Rapport IHES, Mar. 1976.
- <span id="page-229-4"></span>[47] Kuczma, M. Functional Equations in a Single Variable, vol. Tom 46 of Polska Akademia Nauk, Monografie Matematyczne. PWN Polish Scientific Publishers, 1968.

- <span id="page-230-7"></span>[48] Kuczma, M., Choczewski, B., and Ger, R. Iterative Functional Equations, vol. 32 of Encyclopedia of Mathematics and its Applications. Cambridge University Press, 1990.
- <span id="page-230-9"></span>[49] Lipshitz, L. D-finite power series. J. Algebra 122, 2 (1989), 353–373.
- <span id="page-230-2"></span>[50] Loxton, J. H., and Van der Poorten, A. J. Transcendence and algebraic independence by a method of Mahler. In Transcendence theory : advances and applications (Proc. Conf., Univ. Cambridge, Cambridge, 1976). Academic Press, London, 1977, pp. 211–226.
- <span id="page-230-4"></span>[51] Mahler, K. Arithmetische Eigenschaften der L¨osungen einer Klasse von Funktionalgleichungen. Math. Ann. 101, 1 (1929), 342–366.
- <span id="page-230-21"></span>[52] Mahler, K. On a special functional equation. J. London Math. Soc. 15 (1940), 115–123.
- <span id="page-230-3"></span>[53] Mahler, K. Fifty years as a mathematician. J. Number Theory 14, 2 (1982), 121–155.
- <span id="page-230-16"></span>[54] Mendes France, M., and van der Poorten, A. J. ` Automata and the arithmetic of formal power series. Acta Arith. 46, 3 (1986), 211–214.
- <span id="page-230-19"></span>[55] Mercouroff, N., and Weitzman, A. Automatic Analysis of the Execution Time of a Class of Parallel Recursive Algorithms, 1991.
- <span id="page-230-20"></span>[56] Morain, F., and Olivos, J. Speeding up the computations on an elliptic curve using additionsubtraction chains. RAIRO Inform. Th´eor. Appl. 24, 6 (1990), 531–543.
- <span id="page-230-6"></span>[57] Narkiewicz, W. Elementary and analytic theory of algebraic numbers. PWN—Polish Scientific Publishers, Warsaw, 1974. Monografie Matematyczne, Tom 57.
- <span id="page-230-23"></span>[58] Nielsen, N. Die Gammafunktion von Niels Nielsen. Chelsea Publishing Compagny, New York, 1965. Reprinting of Handbuch der Theorie der Gammafunktion (1906) and Theorie der Integrallogaritmus und verwandter Transzendenten (1906).
- <span id="page-230-13"></span>[59] Odlyzko, A. M., and Wilf, H. S. Functional iteration and the Josephus problem. Glasgow Math. J. 33, 2 (1991), 235–240.
- <span id="page-230-0"></span>[60] Parent, D. P. Exercices de th´eorie des nombres. Gauthier-Villars, Paris, 1978. Avec la collaboration de Daniel Barsky, Fran¸coise Bertrandias, Gilles Christol, Annette Decomps, Hubert Delange, Jean-Marc Deshouillers, Khyra G´erardin, Jean Lagrange, Jean-Louis Nicolas, Martine Pathiaux, G´erard Rauzy and Michel Waldschmidt, Avec une preface de Ch. Pisot et un avant-propos de Jean-Louis Nicolas.
- <span id="page-230-11"></span>[61] Regnier, M. ´ Enumeration of bordered words. The language of the laughing cow. RAIRO Inform. Th´eor. Appl. 26, 4 (1992), 303–317.
- <span id="page-230-14"></span>[62] Reutenauer, C. S´eries rationnelles et alg`ebres syntactiques. Master's thesis, Universit´e Pierre et Marie Curie (Paris VI), 1980.
- <span id="page-230-12"></span>[63] Salomaa, A., and Soittola, M. Automata-theoretic aspects of formal power series. Springer-Verlag, New York, 1978. Texts and Monographs in Computer Science.
- <span id="page-230-1"></span>[64] Sedgewick, R. Algorithms. Addison-Wesley Series in Computer Science. Addison-Wesley Publishing Company Advanced Book Program, Reading, MA, 1983.
- <span id="page-230-8"></span>[65] Stanley, R. P. Differentiably finite power series. European J. Combin. 1, 2 (1980), 175–188.
- <span id="page-230-15"></span>[66] Stolarsky, K. B. Power and exponential sums of digital sums related to binomial coefficient parity. SIAM J. Appl. Math. 32, 4 (1977), 717–730.
- <span id="page-230-17"></span>[67] Supowit, K. J., and Reingold, E. M. Divide and conquer heuristics for minimum weighted Euclidean matching. SIAM J. Comput. 12, 1 (1983), 118–143.
- <span id="page-230-18"></span>[68] Tenenbaum, G. Introduction `a la th´eorie analytique et probabiliste des nombres, second ed., vol. 1 of Cours Sp´ecialis´es [Specialized Courses]. Soci´et´e Math´ematique de France, Paris, 1995.
- <span id="page-230-24"></span>[69] Titchmarsh, E. C. The theory of the Riemann zeta-function, second ed. The Clarendon Press Oxford University Press, New York, 1986. Edited and with a preface by D. R. Heath-Brown.
- <span id="page-230-5"></span>[70] Warner, S. Modern algebra. Vols. I, II. Prentice-Hall Inc., Englewood Cliffs, N.J., 1965.
- <span id="page-230-22"></span>[71] Whittaker, E. T., and Watson, G. N. A course of modern analysis. An introduction to the general theory of infinite processes and of analytic functions : with an account of the principal transcendental functions. Fourth edition. Reprinted. Cambridge University Press, New York, 1962.
- <span id="page-230-10"></span>[72] Zeilberger, D. A holonomic systems approach to special functions identities. J. Comput. Appl. Math. 32, 3 (1990), 321–368.

#### R´esum´e

L'objet de cette th`ese est l'´etude d'une classe de s´eries enti`eres solutions de certaines ´equations fonctionnelles, dites mahl´eriennes. Ces s´eries interviennent en combinatoire avec des probl`emes de comptage de mots et en analyse d'algorithmes o`u elles sont li´ees aux r´ecurrences diviser pour r´egner.

La r´esolution des ´equations mahl´eriennes est fond´ee sur les propri´et´es des fractions rationnelles vis `a vis de l'op´erateur fondamental, analogue de la d´erivation pour les ´equations diff´erentielles, et sur l'arithm´etique des op´erateurs sous-jacents `a ces ´equations. Les m´ethodes d´ecrites fournissent `a la fois des proc´ed´es effectifs de calcul et des r´esultats qualitatifs sur les propri´et´es de clˆoture de cette classe et, dans le cas complexe, sur les propri´et´es analytiques des solutions.

Une sous-classe importante de s´eries mahl´eriennes est fournie par les s´eries B-r´eguli`eres, g´en´eralisation des s´eries B-automatiques. Elles sont la traduction, via la num´eration en base B, des s´eries rationnelles en ind´etermin´ees non commutatives de la th´eorie des langages formels et h´eritent de leurs propri´et´es. On peut par exemple d´efinir les notions de repr´esentation lin´eaire, de rang et de matrice de Hankel. Sous certaines conditions simples, une s´erie mahl´erienne est B-r´eguli`ere ; en particulier la plupart des r´ecurrences diviser pour r´egner fournissent des s´eries B-r´eguli`eres.

L'analyse asymptotique des coefficients des s´eries mahl´eriennes complexes s'appuie sur une classification qui met en valeur l'importance des s´eries B-r´eguli`eres, sur des techniques d'alg`ebre lin´eaire et sur des m´ethodes de th´eorie analytique des nombres. Les r´esultats obtenus permettent de traiter les exemples rencontr´es dans la pratique. Ils montrent pour les s´eries B-r´eguli`eres un lien entre le comportement asymptotique des coefficients et le spectre des repr´esentations lin´eaires et dans beaucoup de cas un ph´enom`ene de p´eriodicit´e en ´echelle logarithmique.

Mots cl´es : alg`ebre d'operateurs lineaires, ´equation fonctionnelle de Mahler, theorie des langages, suite automatique, d´eveloppement asymptotique, fonction g´en´eratrice, analyse d'algorithme.

#### Abstract

The purpose of this thesis is to study a class of power series, which we call Mahlerian, solutions to certain functional equations. These series arise in combinatorial theory, for problems involving counting words, and in the analysis of algorithms, where they are related to divide and conquer recurrences.

Methods of solution of Mahlerian equations are based on the properties of rational functions with respect to the fundamental operation, analogue of the derivative for differential equations, and on the arithmetic of operators implicit in these equations. The methods we describe furnish efficient procedures for calculation, qualitative results concerning the closure of this class, and, in the complex case, analytic properties of the solutions.

An important subclass of Mahlerian series is provided by B-regular series, a generalization of B-automatic series. They are the translation, via base B arithmetic, of rational series in noncommutative variables, inheriting their properties, familiar in the theory of formal languages. One can define, for example, notions of linear representation, of rank, and of Hankel matrix. Under certain simple conditions, a Mahlerian series is B-regular ; in particular most divide and conquer recurrences provide B-regular series.

The asymptotic analysis of coefficients of complex Mahlerian series relies on a classification which reveals the significance of B-regular series, on methods from linear algebra, and on methods from the analytic theory of numbers. The results here obtained permit us to handle a number of frequently encountered practical examples. They show, for B-regular series, a connection between the asymptotic behavior of coefficients and the spectra of linear representations. In many cases we exhibit a phenomenon of logarithmic periodicity.