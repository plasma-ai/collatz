Journal of Numb er Theory


MINORATION EFFECTIVE DE LA DISTANCE P -ADIQUE


ENTRE PUISSANCES DE NOMBRES ALGEBRIQUES.�


par Y. Bugeaud (*) et M. Laurent (**) .


Abstract | We use the new to ol of interp olation determinants to get precise lower


b ounds for the p-adic distance b etween two integral p owers of algebraic numb ers. This


work is the p-adic analogue of the two pap ers [] and [] on which it is based, although


several new sp eci�c p-adic ideas are intro duced here.


. Intro duction.


On se prop ose d'adapter au cadre p-adique les r�esultats de [] et de []. Rapp elons


qu'il s'agissait alors de minorer la valeur absolue usuelle d'une combinaison lin�eaire �a


co e�cients entiers de deux logarithmes de nombres alg�ebriques. A cet e�et, on r�eexaminait


la construction de Schneider dans le contexte des d�eterminants d'interp olation. Une


premi�ere traduction p-adique de cette �etude a �et�e entreprise par Y. Bugeaud, cf. []. Nous


intro duisons dans cet article de nouveaux ingr�edients plus sp�eci�quement p-adiques et


am�eliorons ainsi les minorations obtenues dans []. Par exemple, p our ce qui concerne


f



la d�ep endance en p des r�esultats, nous substituons le terme p




- �a son carr�e ; voir le



Corollaire ci-dessous p our un �enonc�e pr�ecis. D'autre part, nous divisons essentiellement


les constantes num�eriques par un facteur 0. De plus, gr^ace �a l'intro duction d'un param�etre


g, nous p ouvons regroup er dans un m^eme �enonc�e les r�esultats du cas g�en�eral avec ceux


obtenus par Dong Ping Ping p our des unit�es principales, cf. [].


La di�cult�e principale du cas p-adique r�eside dans le fait que les p oints consid�er�es


naturellement dans la construction ne sont plus n�ecessairement situ�es dans le domaine de


convergence p-adique de la s�erie exp onentielle. On est donc amen�e �a se placer dans ce


domaine par un arti�ce. Pour ce faire, l'argument le plus simple consiste �a �elever les deux



nombres alg�ebriques consid�er�es 


et 


�a des puissances \su�santes". Nous utilisons ici



r



s



une construction plus sophistiqu�ee. Comme l'on consid�ere des pro duits de puissances 






,



il su�t d'imp oser une seule relation de congruence �a une certaine forme lin�eaire en r et s,


(*) Universit�e Louis Pasteur, Strasb ourg.


(**) Lab oratoire de Math�ematiques discr�etes, CNRS, Marseille.


Y. Bugeaud, M. Laurent


au lieu de deux congruences p ortant resp ectivement sur chacun des exp osants r et s ; d'ou�


provient le gain du carr�e. Il devient alors n�ecessaire de reprendre le lemme de z�eros ainsi


que les r�esultats combinatoires de []. On notera que la construction utilis�ee est l'exacte


duale (au sens de M. Waldschmidt, cf. [] ou le paragraphe XI I. de []) de celle consid�er�ee


par Yu Kun Rui. Il n'est donc pas �etonnant de trouver la m^eme d�ep endance en p que dans


les travaux de Yu Kun Rui, cf. [ ],[0],[].


Nous intro duirons �egalement un autre ingr�edient tout �a fait sp�eci�que aux d�etermi

nants d'interp olation. Pour ma jorer de tels d�eterminants, on p eut soit utiliser le princip e


du maximum, soit �etudier leurs d�evelopp ements en s�erie de Taylor qui font intervenir des


valeurs particuli�eres de p olyn^omes de Schur. Cette d�emarche vaut aussi bien dans le cadre


archim�edien que p-adique. Dans le cas archim�edien, une �evaluation pr�ecise semble assez


d�elicate �a obtenir, et il est plus simple d'utiliser le princip e du maximum comme dans []


et []. Comme les co e�cients des p olyn^omes de Schur sont des entiers rationnels, donc



contenus dans la b oule unit�e de Zp



, les �evaluations p-adiques sont par contre tr�es sim


ples �a e�ectuer, de m^eme que celles de discriminants (voir le Lemme ci-dessous). Nous


obtenons ainsi de bien meilleures ma jorations analytiques que celles d�eduites du princip e


du maximum. En fait, bien que le rayon de convergence de la s�erie exp onentielle p-adique


     - =(p�)



soit �egal �a p



, on notera que lors de la ma joration de d�eterminants d'interp olation



de fonctions exp onentielles-p olyn^omes p-adiques, tout se passe au niveau des estimations


comme si ce rayon de convergence se trouvait ^etre �egal �a .


Les auteurs remercient Dong Ping Ping p our ses remarques et suggestions lors de la


v�eri�cation de cet article.


  


.


Qp


jxjp



Enonc�e des r�esultats.


Soit p un nombre premier. On d�esignera par Qp



une cl^oture alg�ebrique du corps



des nombres p-adiques. Le corps Qp


�v (x)



est muni de la valeur absolue ultram�etrique



= p



, ou� v d�esigne l'unique prolongement �a Q



de la valuation p-adique standard



sur Q



normalis�ee par v (p) = . Soient 


; 


p


deux nombres alg�ebriques sur Q, vus comme



p


�el�ements du corps Qp



. On se prop ose de minorer la valeur absolue de l'�ecart



b


- = 


b


- 


;



ou� b



et b



d�esignent des entiers rationnels p ositifs. Comme dans le cas complexe, cf. []



et [], on notera par h(�) la hauteur logarithmique absolue d'un nombre alg�ebrique �.


Nos r�esultats d�ep endent, entre autres choses, de certaines quantit�es attach�ees au corps



Kv



= Qp (�



; 


). On d�esignera notamment par e l'indice de rami�cation du group e de



valuation dans l'extension de Qp



�a Kv, par f le degr�e r�esiduel de cette extension, par


     


U



(form�e des x Kv



avec v (x) = 0), par Uv



v



le group e multiplicatif des unit�es de Kv



le sous-group e des unit�es principales (celles p our lesquelles v (x - ) - 0), et en�n par t


l'entier - 0 d�etermin�e par l'encadrement


e



:



t�


p







t


< p



p 

Formes lin�eaires de logarithmes p-adiques



Posons




[Q(�



; 

f



appartiennent �a Uv



D =



:



Nous supp oserons dans toute la suite que   

p etit entier p ositif tel que


g



) : Q]


et 


. Soit g le plus






i



U ; (i = ; ):


v



Fixons dans Q


p



une racine de l'unit�e - d'ordre exactement g . Le Lemme ci-dessous


f



montre que - appartient en fait au sous-corps Kv, que g divise p




- , et que les nombres







et 


se d�ecomp osent uniquement sous la forme


mi



�i



= 


�i



; 


i



; (i = ; );



Uv



avec des entiers m



; m



d�etermin�es mo dulo g . Notre r�esultat principal s'�enonce ainsi.



Th�eor�eme . Soient K un entier -, L un entier -, R


Notons



, R



, S



, S


g N



des entiers - 0.


:



+ R




- ; S = S



; 


+ S




- ; N = K L;



g N



S (R + g   - )


la plus grande puissance de p







=



R = R


R + g 

   


=



S + g 

S


u







R



R(S + g - )



Pour tout couple d'entiers p ositifs (b



; b



), d�esignons par p



divisant simultan�ement b


b =



et b



. On notera



!� =(K



�K )



(R - )b



+ (S - )b



K 

Y


k =



k !



:



Supp osons qu'il existe deux classes c


n



et c



d'entiers mo dulo g, telles que :


          


t


p r



t


p s




 

n


r b




 

+ sb



; 0 - r < R


; 0 - r < R



; 0 - s < S


; 0 - s < S



; m


; m



r + m


r + m



s - c


s - c



mo dulo g


   

mo dulo g


t




- L;


- (K - )L:



()



Card


Card



On supp osera aussi que


t



K (L - )p



log p - (D + e) log N - D (K - ) log b


t



()


Alors



D LRh(�


p



(K L 


) - 


p



D LS h(�



) - 0:



p





) - u


:



(K L 


) - u




- 

- p



p 


j�jp



t


p


 

- p e


Y. Bugeaud, M. Laurent


Voici quelques corollaires simples du Th�eor�eme . Soient A


r�eels, tels que




- ; A




- deux nombres



; (i = ; ):


:






b



log Ai




- max






h(�i



);



log p


D



Comme dans le cas archim�edien, notons alors


b


0



b



=



+



D log A



D log A



Commen�cons par un r�esultat asymptotique (c'est �a dire valable lorsque b



ou b



est



su�samment grand) qui, bien que sans utilit�e pratique, nous indique le meilleur r�esultat


num�erique qui puisse ^etre d�eduit du Th�eor�eme .



Th�eor�eme . Supp osons que 


; 


soient multiplicativement ind�ep endants. Pour tout



r�eel c 

0


d�es que b




- b(c; p).



, il existe alors un r�eel e�ectivement calculable b(c; p), tel que


cpg


0



v (�) 


D



(log b



)



log A



log A



;



(p - )(log p)



La fonction b(c; p) est bien sur^ e�ectivement calculable comme dans le cas archim�edien.


Voici quelques exemples de r�esultats totalement explicites.



Th�eor�eme . Supp osons que 

ma joration


        

pg



; 




soient multiplicativement ind�ep endants. On a la


         -         

0 log p


0



log b



+ log log p + 0: ;



; 0



max



log A


log A



:


:



v (�) 


D



(p - )(log p)


f



D



Ma jorant g - p




- , il vient imm�ediatement le



Corollaire . Avec les hyp oth�eses et notations du Th�eor�eme , on a







0


log b



log A


log A



f


p(p




- )




 -  

; 0



+ log log p + 0: ;



v (�) 


D






max



0 log p


D



(p - )(log p)



Consid�erons maintenant dans le cas particulier ou� g = , sp�ecialement �etudi�e par


Dong Ping Ping, cf. []. On obtient imm�ediatement le


Formes lin�eaires de logarithmes p-adiques


Corollaire . Avec les hyp oth�eses et notations du Th�eor�eme , supp osons de plus que







et 


appartiennent �a Uv


p



. Alors


 






log A



��


; 0



v (�) 


max




0


log b



0


log b


0



+ log log p + 0: ;



+ log log p + 0: ;



0 log p


D



log A



(p - )(log p)


 - 0D



D




max



log A



��


; 0



0 log p


D



log A



:



Le nombre 0 apparait deux fois dans les formules ci-dessus comme co e�cient


des termes log p=D et resp ectivement. Si nous d�esignons plus g�en�eralement ces deux


co e�cients par - et -, il est p ossible de choisir arbitrairement leurs deux valeurs, en


rempla�cant le facteur num�erique par une fonction c(�; - ) ad�equate. Le Th�eor�eme ci

dessous fournit une table de valeurs de cette fonction c. Le lecteur int�eress�e par d'autres


valeurs des param�etres - et -, trouvera dans le paragraphe . une description de la


m�etho de de calcul employ�ee.


Th�eor�eme . Pour tout couple (�; - ) appartenant au pro duit f ; ; ; 0; g - f ; 0g,


d�e�nissons c(�; - ) par le tableau


           - =           - =           - =           - = 0           - =


          - = : : : :


         - = 0 : : : :



Supp osons que 

v (�) - c(�; - )



; 


soient multiplicativement ind�ep endants. On a alors la ma joration







0


log b




- 


pg



+ log log p + 0: ;




- log p


D



; 


D






max



log A



log A



(p        - )(log p)


p our tout (�; - ) f ; ; ; 0; g - f ; 0g.



Remarque. Dans certaines applications, on ne disp ose pas de la valeur exacte de D ;


toutefois les r�esultats ci-dessus subsistent g�en�eralement en rempla�cant D par un ma jorant.


. Pr�eliminaires d'analyse p-adique.


Les lemmes techniques contenus dans ce paragraphe nous serviront �a ma jorer �nement


la valeur absolue p-adique de d�eterminants d'interp olation de fonctions exp onentielles

p olyn^omes.


Lemme . Pour tout entier n p ositif, on a l'estimation



n


p 






log( + n)


log p




- v (n!) 


n


p 


:


Y. Bugeaud, M. Laurent


Preuve | On sait (cf. [] Lemme ..) que si


k



n = c0



+ - - - + ck p



; 0 - cj




- p - ; 0 - j - k ;



d�esigne l'�ecriture de l'entier n dans la base p, on a l'�egalit�e



n - c




- - - - - c



k







0


p 

 


Il s'agit donc de montrer que



v (n!) =


p   


:



c



+ - - - + c







log



+ c



:


+ - - - + ck



k


p



k



0



Si l'on �xe c0



0


+ : : : + ck



log p


, on constate imm�ediatement que le minimum de c



k


p



+ - - - + c


;



k



est atteint p our un (k + )-uplet d'entiers (c



) de la forme



(c



; : : : ; ck



j


) = (p - ; : : : ; p - ; c; 0; : : : ; 0):



0



Il su�t donc de v�eri�er que p our tout j - 0; 0 - c - p - , on a







=



log


c




     

j


- + cp



j


+ p



0


- 

j


(c + )p



p 

log p



log



j (p       - ) + c       

autrement dit que



p 

log p




   

log( + c)



p 

log p



; 0 - c - p - ;



cette derni�ere in�egalit�e exprimant simplement la croissance de la fonction x !


p our x - 0.


On d�eduit imm�ediatement du Lemme le


Corollaire. Pour tout entier p ositif n, on a la minoration


!


n�


Y



x


log (+x)



n




- n



v




- !







:



(p - )



n log n




log p



, on a la minoration


!


n�


Y



Lemme . Soient z



; : : : ; zn




 - =


des �el�ements de Zp



0


@



A



v



Y


�i<j �n



(zi




- zj



)




- =


j 


:



Preuve | D'apr�es la formule de Vandermonde


Y




- v


 


(zj




- zi ) = det



z


i




- !




;



�i<j �n


Formes lin�eaires de logarithmes p-adiques



on a



Y


(zj


�i<j �n




- zi



)



!



��


;



= det



j   

z


i


(j - )!



= det



��


zi


j  


n�


Y


 - =




- !



par multilin�earit�e du d�eterminant. Or, p our tout �el�ement z Z



, le co e�cient binomial






z


k







=



z (z �)���(z �k +)


k !



appartient �a Zp



entiers rationnels.


Lemme . Soit - un �el�ement de Q


p



p


, puisqu'il en est ainsi sur le sous-ensemble dense des


tel que v (� - ) - 0. Alors



p



v (�


p


v ( 

p




 - ) = pv (� - ) si v (� - ) <


p                 

- ) = v (� - ) + si v (� - ) 

p                 

p



;



;



v (�




- ) 


=



+ si v (� - ) =



:



p 


p 


p 


Preuve | La formule du bin^ome �ecrite sous la forme


p�                   

X







p


x



p


- = (x - )


p



+



p


j



p 

j 


j


(x - )



j =



montre que



v ( 



- ) - min fpv (� - ); + v (� - )g :



Les deux termes du minimum deviennent �egaux p our la valeur critique v (� - ) =


p



. La



p�



transformation x ! x



multiplie donc par p la valuation v (x - ) en de�c�a de cette valeur



critique, et a joute au del�a, d'ou� le r�esultat.


La s�erie exp onentielle p-adique est convergente dans le disque ouvert centr�e �a l'origine


    - =(p�)



de rayon p



. Le corollaire suivant, dans lequel on utilise les notations du paragraphe


t



, nous p ermettra de nous amener dans cette b oule par �el�evation �a la puissance p



.



Corollaire. Soit - une unit�e principale dans Kv



. Alors




p  






t


p



t


p




e



:



v






 






p�



Preuve | On rapp elle que t d�esigne le plus grand entier h tel que



h�


p


e







. On montre






 






h


p


e



h


p



par r�ecurrence sur h = 0; : : : ; t que v






 


. L'assertion est triviale p our h = 0



et le Lemme p ermet de passer de h �a h + .


Y. Bugeaud, M. Laurent


Remarque. L'argument ci-dessus est du^ �a Yu Kun Rui. On notera qu'il doit utiliser des


t


h p



, �a priori compris



puissances p



-i�emes avec h = t + ou h = t, selon que l'�ecart







e



p�



entre 0 et , se trouve ^etre pro che de l'origine ou non. Gr^ace �a une analyse p-adique plus


pr�ecise, sp�eci�que �a la consid�eration de d�eterminants d'interp olation, nous p ourrons nous


restreindre �a l'exp osant minimal h = t ; c'est essentiellement de l�a que provient le gain











d'un facteur



+



dans les constantes.



p         

Nous devrons utiliser quelques propri�et�es classiques des corps cyclotomiques p our


lesquelles le lecteur p ourra consulter les ouvrages [] et [].


f




-, canoniquement



Lemme . Le group e quotient U



=U



est cyclique de cardinal p



v v


isomorphe au group e multiplicatif des �el�ements non nuls du corps r�esiduel de Kv


f



. De plus,



chaque classe contient une unique racine (p




- )-i�eme de l'unit�e.



Preuve | Prop osition du chapitre de [].


Lemme . Soit - une racine de l'unit�e dans Qp


u�



u


d'ordre exact p . L'extension de corps



Qp



(� )=Qp



est totalement rami��ee de degr�e p



(p - ). Pour tout entier naturel m de la



0


forme m = m



u 0


p, avec m



premier �a p, on a la formule


X


v (�       - ) = u:


m







=




                       - =


Preuve | Prop osition du chapitre de [].


Pour achever ces pr�eliminaires, signalons aussi la version suivante du



Lemme de Krasner. Soient - et - deux �el�ements de Q



. Soient 


= - ; 


; : : : ; �d



les



conjugu�es de - sur Q



p . On supp ose que


v (�   -   - )   - v (�   - �i



p


); ( - i - d):



Alors - appartient au corps Qp (� ).


Preuve | Voir le Th�eor�eme .. de [].


. Un lemme de z�eros.


Nous aurons �egalement b esoin de g�en�eraliser le lemme de z�eros utilis�e dans le cas


complexe, cf. []. En fait, les arguments d�evelopp�es au cours de la d�emonstration de la


prop osition de [] contiennent implicitement l'�enonc�e suivant.



Lemme . Soient a



; a



; b



; b



, des �el�ements d'un corps commutatif K, avec a



= 0; a



=



0. Soient K et L des entiers p ositifs, et soient E



; E



deux sous-ensembles �nis de Z



. Soit



en�n P K[X ; Y ] un p olyn^ome non nul, de degr�e partiel - K - en X et - L - en Y .


Supp osons que




  

Card a



a







r



s



; (r; s) E




- L;


Formes lin�eaires de logarithmes p-adiques



et que




  

Card b



r + b







s ; (r; s) E




- (K - ) L:



Alors, l'un au moins des nombres



); (r; s) E


r



P (b



r + b



r


s; a



s


a



+ E


s



;



est non nul.



Preuve| Supp osons que tous les nombres P (b



r + b



s; a



a



); (r; s) E



+ E



, sont nuls et



r



s


a



Y )



�eliminons la variable Y entre les p olyn^omes translat�es Pr;s (X ; Y ) := P (X +b



r +b



s; a



lorsque (r; s) d�ecrit E


K[X ]:



. Pour cela, on �ecrit P comme un p olyn^ome en Y �a co e�cients dans


X


`



(X )Y


0



; Q


0



= 0 ; ` L:



r


00



P (X ; Y ) =



Q



`



`



`L


Par hyp oth�ese, chacun des p olyn^omes


X



0



0


s



`



0



0


; s



;s0 (X ; Y ) =


00



`L


00



s



)(a


00



a



`


)



Y



; (r



) E



;



P



r 0



Q



(X + b



r



+ b



`


00


r



00


s



; s



) E



. Gr^ace au Lemme de [],



) lorsque (r



s'annule au p oint (b



r



+ b


0



s



; a



a



�xons un sous-ensemble E


et p osons




- E




- = det


 


, de m^eme cardinal que L, tel que






 






s



s


a


0


r



0



�`


+ b



0


r


a



(r ;s


0



`L


0 0



0



= 0;


s0 �`


a


00



)E


- 0


r







0



�(X ) = det



Q` (X + b



):


r



a


00



+ b



:



0



0



`L


0



;s


00



a



)E


00


s



) E



Fixons maintenant un p oint (u; v ) de la forme (b



s



(r


r


; a



) avec (r



00 00


; s



.



0


; s



) E


`



0



0


(u; v ) = 0 ; (r



Regardant les �egalit�es Pr


0



0 ;s0



, comme un syst�eme de n =: Card L =



; (` L), il est clair que le d�eterminant


k`



Card E



�equations lin�eaires en les n variables v



�(u) de ce syst�eme lin�eaire s'annule. D'autre part, si Q



(X ) = q`



X



+ - - �, alors �(X ) =



`



k



+���+kn



q




- - - qn




- X



+ - - - est un p olyn^ome de degr�e k



+ - - - + kn




- n(K - ) - L(K - ).



00


D'ou� la contradiction lorsque (r


. Preuve du Th�eor�eme .



00


; s ) d�ecrit E



.



Soient K ; L; R



; R



; S



; S



des param�etres entiers satisfaisant les conditions () et ()



du th�eor�eme. On raisonne par l'absurde et on supp ose donc que


pt




               

() j�jp < p



(N 


)�u


:



e



Rapp elons que 


et 


se d�ecomp osent uniquement sous la forme


Y. Bugeaud, M. Laurent


mi



�i



= 


�i



; (i = ; );



avec des entiers m



; m



d�etermin�es mo dulo g . On notera que, par d�e�nition de g, les



nombres m



; m



; g sont premiers entre eux.



Les �etap es de la d�emonstration sont alors parall�eles �a celles du cas complexe, cf. []


et [].


.. Construction d'une matrice M.


Nous allons extraire une matrice M de la matrice M de format N   - RS dont les


co e�cients sont les nombres










r b



+ sb


k



`r



`s






 


t


p



t


p



;



ou� (k ; `) (0 - k < K ; 0 - ` < L) d�esigne l'indice de ligne et (r; s) (0 - r < R; 0 - s < S )


d�esigne celui de colonnes. La num�erotation choisie des lignes et des colonnes est ici sans


imp ortance.



Lemme . Fixons des entiers c



et c



v�eri�ant la condition () du Th�eor�eme et notons



c = c



+ c



. Alors la matrice extraite M, form�ee des colonnes de M d'indice (r; s) v�eri�ant


s - c mo dulo g, est de rang maximal, �egal au nombre N de ses lignes.



m



r + m



Preuve| L'hyp oth�ese () signi�ent que les sous-ensembles de Z



E


E



= f(r; s); 0 - r < R


= f(r; s); 0 - r < R



; 0 - s < S


; 0 - s < S



; m


; m



r + m


r + m


 


s - c


s - c



mo d g g


mo d g g



v�eri�ent les deux conditions







t


p



r



t


p s



Card



n


 


; (r; s) E




- L



Card fb



r + b



s; (r; s) E



g - (K - )L



requises par le Lemme . Remarquons que



E



+ E




- f(r; s); 0 - r < R; 0 - s < S; m



r + m



s - c mo d g g :



Une relation lin�eaire non triviale entre les lignes de la matrice M se traduit alors par


l'existence d'un p olyn^ome P (X ; Y ), non nul, de degr�es partiels en X et Y resp ectivement


ma jor�es par K - et L - , et s'annulant aux p oints






b



r + b



t


p r



t


p




 

s



s; 






; (r; s) E



+ E



;



contrairement �a la conclusion du Lemme .


.. Ma joration analytique des mineurs de M.


Soit   - un mineur d'ordre N   - N extrait de la matrice M. Nous nous prop osons



d'�etablir la ma joration suivante de j�j



, lorsque j�j


0



est p etit.



p



p


Formes lin�eaires de logarithmes p-adiques



Lemme . Supp osons que


alors



v (�) 

t










N 


t


p


e



p



v (�) 


N K (L - )


e







+ u


N log N


log p



:



Preuve| Apr�es avoir num�erot�e les lignes et les colonnes de la matrice extraite, �ecrivons











��


rj


- = det



t



sj



b



+ sj b


ki






 


p



`



r



t


p `



i



j



i



;



:


:



Comme


en substituant 

avec



m


= 

0



r



= 

��


r



+ m



sj



m


b



m





j


; 


+ sj b


ki


0



�i;j �N


- c mo d g ; (j = ; : : : ; N );


, il vient la formule


P


t







cp



(



)






rj



t


p `




- = 


0


;





i



`


t


p



i


`



sj






 


j



i






�i;j �N







= det



Il s'ensuit en particulier que v (�) = v (�



). D'autre part, d'apr�es (), puisque



b


- = 


b


- 


m


= 


m


- 


b



b





b



b





est de valuation p ositive, m


g . Si l'on p ose



b



et m


~



b


~



sont n�ecessairement dans la m^eme classe mo dulo



b



b


- 



- = 


il est alors clair que v (�) = v (�). En d'autres termes, il su�t de d�emontrer le lemme



lorsque 


= 


et 


= 


sont des unit�es principales.


u



Rapp elons que u d�esigne l'entier tel que p



divise exactement pgcd(b



; b



). Une



di�cult�e suppl�ementaire appara^�t si u - 0 ; p osons alors



0


b



=



b


p



0



=



b


p



; - =



0


b




b0





; b



u


t



u



et montrons l'existence d'une racine p


0


b



-i�eme de l'unit�e 

   

b0 pt



dans Kv




:



, telle que







) 


N 


v (�




- 


e


A cet e�et, remarquons que















Y. Bugeaud, M. Laurent


!


     

t


p



= v (�) 

  

t


p



u



v






p


 


+ u 


+ u;



= v



�~


b





e



N 




par hyp oth�ese ; autrement dit


X



+ u 

u



p 

+ u;



v (� - - ) = v (�) 


N 


e



p 






ou� l'indice de sommation - d�ecrit l'ensemble des racines p



-i�emes de l'unit�e dans Q



. On



p


utilise alors un argument standard p our montrer que - est pro che d'une, et d'une seule,


u



de ces racines de l'unit�e. De fa�con pr�ecise, classons les racines p


sorte que


u



-i�emes de l'unit�e de telle


u



v (�               -               

Par l'in�egalit�e ultram�etrique, on a



) - - - - - v (� - �p



):







v






��


 


= v (��


X



v (� - ) 



- 


) - v (� - 

  

t


p



) ; (� = ; : : : ; p


 


):




 


Il vient donc



+ u 


+ u:



v (� - 





) +



N 


e



p 


�pu =


�=



D'apr�es le Lemme , la somme ci-dessus est �egale �a u. Il s'ensuit tout d'ab ord que



v (� ��



) 


, puis que v (� ��



) - v (� ��



). En e�et, en cas d'�egalit�e v (� ��



) = v (� ��



),



p�


et toujours gr^ace �a l'in�egalit�e ultram�etrique, on aurait







p 


= v






 

 






= v (�


 



- 


) 


;



w 

p



(p - )



w


ou� p



d�esigne l'ordre exact de la racine de l'unit�e







= ; d'ou� la contradiction. Le Lemme


t


p



de Krasner montre alors que 


appartient au corps Qp


w



(� ) - Kv



. Il s'ensuit que 


= .



En e�et, d�esignant maintenant par p


w             


l'ordre de la racine de l'unit�e 

t



p



(p - ) - e < p



(p - );



, on a


w 

(p   - ). Il vient



puisque l'indice de rami�cation de l'extension Qp (�


ainsi w - t. Posons


0 0


0 b b



)=Qp


:



est �egal �a p











= 



- 

u


p



Formes lin�eaires de logarithmes p-adiques


= , le Lemme montre alors que


u !



Comme 


�p










 

  






u



p



~


�) = v



v (�) = v (






 





= v



= v (� - 

0



0


) + u = v (� ) + u:



De mani�ere alternative, on notera que l'�egalit�e v (�) = v (� ) + u r�esulte aussi directement


des in�egalit�es ultram�etriques ci-dessus. Gr^ace �a (), on a donc bien la minoration annonc�ee:






0



b


b



0


v (� ) = v (�) - u 



 

t


p


N  

e



On p eut supp oser sans restriction que p ne divise pas b


A partir de la relation



=



0


b


b0



.



0


�b



0


b



0


b



)



:


0


. Notons alors - =


;



0


b





=



( - 

  






0


 - 

 






0





=



t


p


en remarquant que 

0 t



= , on obtient la formule











t


p



`



`i



sj



i



sj


; (  - i; j  - N ):


b



b



p



`



sj



0


b



t


p



0


�b



i







= 



- 


0





Notons que, p our tout b Zp, l'application a ! a


n



:= exp p



(b log p


 


a) r�ealise un



dans lui-m^eme.



homomorphisme de group e injectif du disque


D'apr�es le corollaire du Lemme , on a



a Qp ; v (a - ) 

; (i = ; );



p�




 

0


v (�







t


p



t


p


e


t


p







v






 


i




 

) 


p 


et d'autre part,



0



(N 


) 


;



e



p 


comme on vient de le voir. Elevant alors les deux membres de l'�egalit�e ci-dessus �a la


0



puissance =b



, il vient


p


    


=(�


=(�



t







�p



`



s



0


=b



t



i



j




- `


- `



`i sj



t


p


t


p



sj


sj


0



i;j


Zp, on d�eduit du Lemme que j�i;j



0


�b


0


 



 -  

( + 


)


)



i


i



0




0


); ( - i; j - N );



jp


0




- .



. De plus, comme `



sj



=b



�t


- p



avec �i;j



Qp



i



Substituons maintenant les expressions ci-dessus dans le d�eterminant   

in�earit�e du d�eterminant, il vient



. Par multil



- det


X




I �f ;:::;N g



(�



)



t


p



`



(rj



b



+ sj b



ki


)



(r



+s


t




- )


(r



+s



j



j



0






  

= det


P


ki


= b


P


ki


= b




 

)



i


ki



p



( + �i;j



0





ki !


 

(rj




  

+ sj




- )



`


0


I



j - )



�i;j �N


 

0



i



j



( + �i;j







)



()



ki



!




   

N �jI j 0


  


�i;j �N



0


Y. Bugeaud, M. Laurent


ou,� p our tout sous-ensemble de lignes I, on a not�e


0



i I


i = I



'i (z



) ; : : : ; 'i



(zN



)



0


() �I


avec









'i



A



= det



@


 


) ; : : : ; �i;N


z



'i



(zN



)



(z


t



p `



i



'i (z ) =



i;


ki


z


ki !



i


!



j







; zj


0



= r



+ - s



; ( - i; j - N ):



j



D�evelopp ons ensuite le d�eterminant 

I


0



gr^ace �a la formule de Laplace:


X



0



() 

I



)



�J







0


I ;J






I ;J



ou� �J



= �, et



(zj







J �f ;:::;N g


Card(J )=Card(I )


 

0






'



=


(z



= det






�i;j



'i



)



:







0


I ;J = det



i



j



i I


j J



; 

I ;J



Puisque les zj



appartiennent �a Z



p



, on minore trivialement


!


Y






 


ki








- �v


 

t


p


  

p


t


p



() v



0


I ;J



X


(


i = I



!




- 

p   


);



i = I


j = J


:



:



gr^ace au Lemme . Notons


! := log


Or, par in�egalit�e ultram�etrique,


           








ki


k



i = I


+


X


=



k =


 


(�



k   

(�)







t


p


p







v (! ) = v



logp 


= v



t


p










- )


k


t


 


e



p 


Les fonctions '



sont donc analytiques dans une b oule ouverte centr�ee �a l'origine de rayon



i


- , et s'y d�evelopp ent en s�erie de Taylor:


X










(`i




- (� - ) - - - (� - ki



+ )




 - �ki




 

z


- !


0








- �ki



'i



(z ) =



(`i ! )



z



:



=



X


- N






ki



! )




- !ki !




- �ki



Rep ortons maintenant cette formule dans le d�eterminant d'interp olation 


. Pour



I ;J


simpli�er l'�ecriture, p osons n = Card I = Card J, et supp osons que J = f ; : : : ; ng.


Par multilin�earit�e du d�eterminant sur les colonnes, il vient alors


0



��






(`i



;



�j



X



n


Y


j =


 

  

z


i



! - - - - - 


0


�I ;J



=


=




 

�ki


P


(


!



i I


�j �n


P



@



z


j


�j


 

j


 


�j


ki



!



A det


��



(�



;:::;�n


X



) Nn


det



�j


! )


 





�j


`


i


!



()



�ki




- det



�j


ki



�j 


ki



)



n



0��


P


  


<���P<�n







k



j



i


Formes lin�eaires de logarithmes p-adiques


cette derni�ere �egalit�e provenant du fait que les d�eterminants dans le membre de droite de


la premi�ere ligne changent de signe, lorsque l'on p ermute deux indices de sommation �j



et �j



. Remarquons maintenant que le quotient


                  -                   

�j



det


Y


�i<j �n



z


i


(zi




- zj



)



n'est autre que la valeur d'un p olyn^ome de Schur �evalu�e en des p oints z


Lemmes et , on a donc


0


!


n�



. D'apr�es les



Zp



n log n


;


log p




 

v



�j


det (z


i




- v



)A


 

!



n




- n



j






 

)




- v


  



 






Y


@ (zi


�i<j �n


 



- zj



+ - - - + �n


p 

  


Y


- =




- !




- n



et d'autre part


Il vient donc


0



(p - )


 

n



v







! - - - - - 




:



n



+ - - - + �n )




- v (! )



X


i I



k



i







+



n log n


log p



;



v (�



) - min






 

v (! )  


(�



I ;J


p             

ou� le minimum est pris sur les n-uplets d'entiers (�



; : : : ; �n


;



(p - )



< - - - < �n


n log n



ki . Comme


  

max


p 


et



Pn


j =



�j







P


i I



v (! ) 


t


p


e







X


ki


i I



) v�eri�ant 0 - 

!



il s'ensuit que


   

0



(



p  

)


ki - v (! )




- n




- n



X


i I



i



n



v (�


I ;J







) 


v (! ) 

(







+



=



log p




- n



n




- n


  

t


p


 

e



n


X


i I


n




- n


!


ki



;


;



X


i I



k



max



v (! )



(p  - )


! )


n log n


 

log p



n


!


i



:





p 

X


- k


i I







n log n


log p


t


p



Rep ortant dans (), il vient gr^ace �a () et �a la minoration


!


t XN



e



p�




- n


- n









i=


N (K - )



0


v (�I



p


) 

e


t


p


 

e



ki







n log n


log p




N log N


 

log p



:







n


n


La formule () montre alors que


        

0



Y. Bugeaud, M. Laurent


t



0







p



(n




- n)



v (�) = v (� ) - min


0�n�N


t


p



(N - n)v (�


 


) +



t


p





N (K - )


e


t








  

  

- n



p



N (K - )


e



N log N


log p


N log N




log p



e


n


) +



(N - n)(N 

t






=



min


0�n�N



e


t


p



N (K - )


e



(N




 - N )


e



p











N log N


log p



;



d'ou� s'ensuit le lemme.


.. Minoration arithm�etique de j�jp



.



Nous commen�cons par un r�esultat combinatoire qui joue le r^ole du Lemme de []


dont nous rapp elons ici l'�enonc�e.



Lemme . Soient K, L, R et S des entiers - . Posons N = K L et `�



= [(� - )=K ],



( - - - N ). Pour chaque suite d'entiers (r



; : : : ; rN ) compris entre 0 et R -, et telle



qu'aucun entier ne soit r�ep�et�e plus de S fois dans la suite, on a l'encadrement


N


X



M - G 


`� r








- M + G;


   

N LR




- =



ou�



(L - )(r



+ - - - + rN



)








  

N


RS



:



M =



; G =



Le r�esultat suivant coincide avec le Lemme lorsque g = .



Lemme 0. Soit K ; L; R; S; g des entiers -, m



; m



; c, des entiers rationnels. On supp ose



que les entiers m



; m



; g sont premiers entre eux. Notons N = K L et `



= [(� - )=K ] ( 



- - N ). Soit (r



; s



); : : : ; (rN



; sN




                    

) une suite de N couples d'entiers, deux �a deux distincts,



et v�eri�ant les conditions



(�) 0 - r�




- R - ; 0 - s�




- S - ; m



r�



+ m



s�




- c mo dulo g ;



p our tout - = ; : : : ; N . On a alors les encadrements


N


X



M


M




- G


- G










- =


N


X


- =



r



+ G


+ G



;


:




- M


- M



`�


`�




 

s�


Formes lin�eaires de logarithmes p-adiques



avec



+ - - - + rN


+ - - - + sN



)


; G


)


; G



=


=









g N



g N



L



M


M



=


=



(L - )(r


(L - )(s



N L(R + g - )


N L(S + g - )



(S + g - )



;


:



L



(R + g                            - )


Preuve | Montrons le premier encadrement ; le deuxi�eme s'en d�eduisant par p ermutation


de R et S . Notons



0



= g =g


0



g



= pgcd(m



00


; g ); g



0


:



0



En particulier m


0



0


et g


0



sont premiers entre eux. Soit c



l'entier compris entre 0 et g




- tel



que m



c




- c mo d g



. Les relations m


0



r�



+ m


0



s�




- c mo d g p our - = ; : : : ; N, montrent



alors que les r�



sont congrus �a c



mo dulo g


0 0



. Ecrivons donc







+ g



0





; 0 - r�



0



r�



0


= c



0


r




- R



:=






R 

0


g



; (� = ; : : : ; N ):



D'autre part, la m^eme congruence m


00



r + m s - c mo d g montre que p our r �x�e, la classe



0



i



de s mo dulo g



est uniquement d�etermin�ee. Il y a donc au plus S



=



h


S 

g 00



+ couples



d'entiers (r; s) v�eri�ant (�) p our lesquels la premi�ere co ordonn�ee r est �x�ee. Le Lemme



0


ci-dessus appliqu�e �a la suite d'entiers (r



0


; : : : ; r


N


N


X


0



) nous fournit alors l'encadrement



0



0


- G







0



`� r�




- M



+ G ;


0



avec


Notant que



0


M


PN


  - =



=


`�



=




- =


0



L


0



+ )


0






:



N



+ - - - + r



)



=



N



0


; G



:



N L(R


0



0


M


0


(L - )(r


(L�)N



S



, il s'ensuit que


N


X



0


G







M


Ma jorant alors trivialement


0



0


- g



`�



r








- M



+ g


00



:




- =


0



G





;


- G







0







S + g


00


g



R



+ 


R + g


0


g


0



il vient



N L(R + g




- )



; S





N



Lg


00



0


g



G



0







(S + g




- )


Y. Bugeaud, M. Laurent


Rapp elons que nous avons d�e�ni


K               

Y



!� =(K



�K )



+ (S - )b


G



G



N LS



R(S + g - )



(R  - )b


b =


g N



N







=



R + g 

R







=



; 


k !


k =


S + g  

=


S







;


g N


S (R + g - )



=



:



N LR



Lemme . Soit - un mineur non nul d'ordre maximal N - N extrait de M. On a alors


la minoration:







) + 



 

) :



log j�jp



D N


- 

e



log N + (K - ) log b + 


t


p LRh(�



t


p LS h(�



Preuve| Ce lemme corresp ond �a la Prop osition de [] : il s'agit de l'analogue p-adique


du Lemme de []. On utilise ici la version suivante de l'in�egalit�e de Liouville: p our tout


p olyn^ome P (X ; Y ), �a co e�cients entiers, et p our tous nombres alg�ebriques - et - contenus



dans Qp, tels que P (� ; - ) = 0, on a la minoration


n


[Q(� ;            - ) : Q]







log jP (� ; - )jp - 


log jP j + (deg



P )h(� )



;



X



P )h(� ) + (deg Y



ef


ou� e et f d�esignent comme pr�ec�edemment l'indice de rami�cation et le degr�e r�esiduel de



l'extension de corps Q



, et ou�



p



(� ; - )=Qp



jP j = maxfjP (x; y )j; x C; y C; jxj = jy j = g


d�esigne la \norme sup" du p olyn^ome P . Cette version de l'in�egalit�e de Liouville r�esulte


par exemple du Lemme . et de l'exercice du chapitre de [].


Consid�erons le p olyn^ome



b










r



Y



+ s� (i)


ki



b



PN


X i=




- (i)



`



r� (i)



PN


i=



`



s� (i)



i



i



P (X ; Y ) =



X


 


sg(� )



N


Y


i=



;



ou� - d�ecrit le group e sym�etrique SN



, et ou� sg(� ) d�esigne la signature de la substitution - .



t



t


p



p


Il est clair que - = P (�


     


; 


). D'autre part, la ma joration


�(K �)N = YN !�


+ (S - )b



(R - )b



N =


jP j - N



k



N =



(K �)N =


b



;



!



= N



i


i=


a �et�e �etablie dans le Lemme de []. La preuvese p ousuit alors comme dans le cas


archim�edien. Le Lemme 0 nous fournit maintenant les estimations


X



M




- G







`i



r




- M



+ G



;




- (i)


Formes lin�eaires de logarithmes p-adiques


X



M




- G







s� (i)




- M



+ G


=



;


 




LRN


LS N



avec



`i





g N



L



G


G


D�esignons par V



(resp. V



=


=



N L(R + g - )


N L(S + g - )



(S + g - )



g N



L







=



:


(resp. M



+ G



(R + g - )



) la partie enti�ere de M



+ G



), et par U



(resp. U


~



) le plus p etit entier - M


t


p




- G


t


p



(resp. M



t


p V




- G


~


P



). On a alors la formule


!



;



~



t


p



V




- = P (�



; 


) = 






;



pt





pt





ou�



P (X ; Y ) est un p olyn^ome �a co e�cients entiers, dont la norme jP j est �egale �a jP j, et dont



les degr�es en X et en Y sont resp ectivement ma jor�es par V


~




- U



et par V


t


p




- U


t


h(�



. Appliquant


), on obtient



l'in�egalit�e de Liouville ci-dessus au p olyn^ome P et sachant que h(�


i


la minoration



) = p




 

)



~


P j + p



:



t




  

t


p


; 


n


log j



p



t




- U





(V



~


log jP






 



- U



)h(�



t


) + p (V



i


)h(�



j



p



D


- 

e



Puisque j�



j



= j�



jp



= et que U


D   


i




- Gi



p our i = ; , il vient



p




- Vi



)



log j�jp




- 


log jP j + G



t


p



h(�



) + G



t


p h(�



:



e


On obtient alors le lemme en utilisant la ma joration ci-dessus de jP j et en substituant aux



G



leurs valeurs.



i


.. D�emonstration du Th�eor�eme .


Sous r�eserve de la ma joration (), les Lemmes et fournissent l'encadrement suivant



de log j�j


t



:



p






log N + (K  - ) log b


t



p



log p


e



D N


- 

e







N K (L - ) + N log N - log j�jp



LS h(�



+�


Apr�es multiplication par e=N, on ab outit �a l'opp os�e de ().



p



LRh(�



) + 


t


p




 

) :


Y. Bugeaud, M. Laurent


. Mo de d'emploi du Th�eor�eme .


Simpli�ons tout d'ab ord l'hyp oth�ese () en la rempla�cant par une in�egalit�e plus forte.


Pla�cons nous maintenant dans le contexte du Th�eor�eme et p osons:







; (i = ; ):



0


D


Soit d'autre part



=



D


; ai


log p



=



D log Ai


log p


0




- max






D h(�i


log p



)


;



B - D



log b =



D log b


;


log p



un nombre r�eel - 0 que l'on �xera ult�erieurement. Comme t - 0 et que e - D, la condition


0 0



()



K (L - ) - D



log N + (K - )B + 


LRa



LS a



implique alors ().


.. Choix des param�etres et estimations.


Soient k et ` deux constantes   - 0. On �xe alors


L = [`B ] + ; K = [k g La



a



] +



+ 

i



=a


=a



+ ; S


+ ; S



R


hp



=



hp


g La



i


i



=


=



hp


hp



g La



g (K - )La



=a



+



:


i



R



=



g (K - )La



=a



+ :



Par d�e�nition m^eme des quantit�es R


R


0


()


R



; S


S


S



; R




- g L


- g (K - )L:



; S



, on a les minorations



Nous allons maintenant ma jorer les termes 

0



LRa



; 


LS a



et (K - )B, qui interviennent



dans le membre de droite de ()



. On notera que les estimations obtenues sont tout �a fait



analogues �a celles des Lemmes et de [], qui coincident essentiellement avec les deux


lemmes suivants lorsque g = .


Lemme . On a la ma joration



a


a



a


a



+


+



g a


g a



:



+


+



p


g La


p


g La



+


+



g a


g a









Ra


S a









p


g (K  - )La


p


g (K  - )La



Preuve | Montrons la premi�ere ma joration ; la deuxi�eme s'en d�eduisant en p ermutant a



et a



. On part de la formule



g K La


(S + g - )



:







Ra



=



(R + g - )a


0






Formes lin�eaires de logarithmes p-adiques


Comme dans le Lemme de [], utilisons les estimations


p



R + g - = R


S + g  - = S


p



+ g - + R


+ g - + S


p




- - R


- - S


p



+ g - +


p



g (K - )La



=a


=a



+ g - +



g (K - )La


p



=a



+ g - +




- R



< +


p



g La



=a



;


=a



g La


- p



g (K - )La



=a




- S



< +


  


g La


S



=a



+ g 


;



:



S + g 


g La




S



=a


g a



g (K - )La



=a



g (K - )La


p



Cette derni�ere minoration montre que


p



a



g K La


(S + g - )



(S



+ g - )a







g (K - )La


(S + g - )







g (K - )La


p




 

p


g (K   - )La




p



a



g La



a







:



D'autre part, on ma jore


(R + g        - )a



g a



+



g La



a



+



g (K - )La



a






:







Regroupant les diverses estimations, on trouve la ma joration annonc�ee.


0



Nous p ouvons maintenant reformuler la condition ()



en une relation num�erique



simple entre les param�etres k ; `; B ; a



; a



. Posons - = ` +



, de telle sorte que



B


`B < L - < L - `B + = �B :



On minore


tandis que l'on ma jore



K (L - ) - k g La



a




- `B - k `



g B



a



a


a



;



a



(K - )B - k g La



a




- B - k g B a



a



(`B + ) = k `g B



+ k g B a


g �B a


+



a



:



D'autre part, le Lemme nous fournit la ma joration


p p g La


=



g La


+


g �B a


+



a


a


p



+


a



L


+


+







LRa









k g L


p



a



g a


=


B


=




p


B



+


p


g a



!


 

B



a



;



a


=


+







k 


�g B



k - g B


a a



en tenant compte des minorations g - ; a




- ; a




- . Par sym�etrie, la m^eme ma joration



vaut p our 


LS a



. On ma jore en�n


N = K L  - k g L



a a



+ L - k 


g B



a



a



+ �B :


Y. Bugeaud, M. Laurent


0



Rempla�cant les termes intervenant dans ()



par les diverses estimations ci-dessus et



divisant par g B


00



a



a



, il s'ensuit que la relation


p =



g B







0



D



log






k 


a



+ �B






p


B



g B







k


+


B



+



()



k `




- k ` 


k 





B



+



;



a



a


a



0


ou� le membre de droite tend vers 0 quand B tend vers l'in�ni, implique l'in�egalit�e ()



.



0


Il nous reste maintenant �a comparer B    - D


[]. Rapp elons que nous avons p os�e



0


log b avec b


  

b



, comme dans le Lemme de


  

b


+


a



log p


K 

Y


k !


k =



0


b



=



b


D log A



=



b


D log A



+



a



!� =(K



�K )


:


+ �(K );



(R          - )b


b =


Lemme . On a la ma joration


0



+ (S - )b



log b - log b



+ log log p 


log k - log +



ou� - d�esigne la fonction d�ecroissante de la variable r�eelle x - :




     

�(x) = log



p 

+ x 

(x  - )



p


x


:



Preuve | Il a �et�e �etabli dans le Lemme de [] que


!




- =(K



�K )







K 

Y


k =



p


log ( - (K - )= e)


K   


+



log K


K (K - )



:



k !




- exp






 - log (K - ) +


p







log(



)



e



N�egligeant le terme n�egatif 



 - (K �)=


K 


+



log K


, il vient


K (K �)


=


e


 -  

a b b


=



(R - )b



+ (S - )b



b 

 

 


(K - )









+


+



(K  - )


p - p




- p


g La



p


K 


a


=


e :


 


+





e


p



a


b


+


a



K 


K






b


a



p



k



On obtient ainsi


0


log b     - log b



+ log log p - log



(K - )


p



+



K 



- p


K



:



+ log



k - log +



(K - )


Formes lin�eaires de logarithmes p-adiques


.. Preuve du Th�eor�eme .


On s'int�eresse �a la valeur asymptotique de la constante c, de telle sorte que seuls les



0



0



termes de plus haut degr�e en B sont �a consid�erer. Soit - un r�eel - . Fixons B = - D log b



.



Comme le terme reste - du Lemme tend vers 0 quand K tend vers l'in�ni, il est



0


clair d'apr�es ce m^eme lemme que D



0


log b - B lorsque b



est su�samment grand. La



d�emonstration se scinde en deux alternatives analogues �a celles rencontr�ees dans le cadre


archim�edien.


Supp osons tout d'ab ord que p our toute classe c mo dulo g, on ait



r + b







Card



n


b



s ; 0 - r < R



; 0 - s < S



; m



r + m



s - c mo dulo g



; 0 - s < S



Card



n


(r; s) ; 0  - r < R



; m



r + m



Puisque 

n


t


p



r


 

0



; 


sont multiplicativement ind�ep endants, on a de m^eme


                  


t


p s



Card







; 0 - r < R


Card



; 0 - s < S


n



(r; s) ; 0 - r < R



; m



r + m



s - c mo dulo g



; 0 - s < S



; m



r + m



=


s - c mo dulo g


=


s - c mo dulo g


 





:




:



D'apr�es ()


Xg n


Card


c=


Xg n



, on a alors



s



t



p





r



t


p



; 0 - s < S



; m



r + m



s - c mo dulo g


     


= R



S




- g L







; 0 - r < R



Card



b



r +b



s ; 0 - r < R



; 0 - s < S



; m



r +m



s - c mo dulo g



= R



S




- g (K �)L:



c=


Le princip e des tiroirs nous fournit alors des entiers c


Th�eor�eme soit v�eri��ee. D'autre part, la condition ()


l'in�egalit�e


p



; c


00



tels que la condition () du


se r�eduit asymptotiquement �a



k `




- k ` 


k `




- 0



lorsque B est grand. On choisit alors les param�etres k et ` tr�es pro ches par valeurs



est minimale



sup�erieures des valeurs limites k =



; ` = , p our lesquelles la quantit�e k `



; b



g= log p, le Th�eor�eme nous fournit


0



et vaut



. Ma jorant trivialement u - log minfb



la ma joration


v (�)       

0



0



p


p 


(p - )(log p)



c



pg



K L + u 


D



(log b


0



)



log A



log A



p our b



su�samment grand, d�es lors que la constante c



est - = .



Supp osons maintenant qu'il existe une classe c mo dulo g telle que



r + b







Card



n


b



s ; 0 - r < R



; 0 - s < S



; m



r + m



s - c mo dulo g






:



; 0 - s < S



Card



n


(r; s) ; 0  - r < R



; m



r + m



<


s - c mo dulo g


Y. Bugeaud, M. Laurent


Dans cette situation, nous allons �etablir la ma joration plus �ne


p 00



c



g



log A



a



+ u 


D



v (�) - g D



0


log +



k �g B a



0


log b



log A



0


p our b



su�samment grand, lorsque la constante c



(log p)


00



est - =.



Le princip e des tiroirs montre alors qu'il existe un couple d'entiers (r; s) = (0; 0)


v�eri�ant



jr j < R



; b



r + b


r



s = 0; m


0



r + m


s



s - 0 mo dulo g :


;



Posons


de telle sorte que


On �ecrit alors



; jsj < S


0



=



pgcd(r; s)


0



r



=


b



; s


pgcd(r; s)


0



b



= nr


0


nr



; b


�ns



= �ns


0 Y


=


n



:






 


r







0



0


�s


- - 


b




- = 



- 



- 


:




 


=



= 

0


avec n


X


n



premier �a p, le Lemme montre que


v (� - ) = u:



Comme n = pgcd(b



; b



0 u


) = n p







=



�=


Pro c�edant comme dans la preuve du Lemme , il existe une unique racine n-i�eme de l'unit�e


- telle que


0 0


r �s




- ��


0


r



n



0


r


v (�


d�es lors que v (�) 


+ u. Le Lemme de Krasner nous montre maintenant que 


v (�


0


�s



) - v (�) - u;


0



); (�




- ��



) - v (�



�s


- - 


= ; - = �);



p�


0


r


(�



) - Kv



0



0


s





m



. On p eut donc �ecrire - sous la forme - = 



- avec



appartient au corps Q



p



t


p







= , puisque la classe dans U



=Uv



de la comp osante de - d'ordre premier �a p est



v



engendr�ee par les classes de 

t



et 


, et que l'ordre de la comp osante p-primaire de 


divise p


- Uv



par l'argument de rami�cation d�ej�a utilis�e dans la preuve du Lemme . Comme


r 0 �s0



est de valuation p ositive, la r�eduction mo dulo U



entra^�ne de



et que 



- ��



v



plus la congruence d'entiers


Il s'ensuit que



0


s



+ m mo dulo g :



m



r



0


 - �m



m - pgcd(r; s) - m



r + m



s - 0 mo dulo g :



0



Posons alors g


0



= g =pgcd(m; g ). La congruence ci-dessus montre que pgcd(r; s) est divisible



par g



. On obtient ainsi les ma jorations


R


0






0



0


; js



j 


S 

0


g



:



jr



j 


g


Formes lin�eaires de logarithmes p-adiques


Appliquons maintenant l'in�egalit�e de Liouville au p olyn^ome X - Y . Il vient


              



- 

- 


0



0


r



�s


- ��


m










p



; 

; 


; �) : Q]


; �) : Qp



]



log +


R


log +



R






0


g



S






0


g



log








��



h(�




[Q(�


[Qp (�






0


g



) +


S




 

0


g



h(�




 

)







h(�


0




[Q(�



; 


; �) : Q]



) +



h(�




 

) :



ef



D'autre part, 


est une racine de l'unit�e d'ordre exactement g


m



. On ma jore alors




[Q(�



; 


; �) : Q]




[Q(�



; 


) : Q] - [Q(�


ef



) : Q] - [Q(� ) : Q]



ef









0



D g



t�


p


e



(p - )



0




- D g



:



La ma joration annonc�ee se d�eduit alors imm�ediatement des estimations



a


a



0


D (R


0


D (S




- )h(�


- )h(�



) 

) 


p


k g La


p


k g La









p


p



k �g B a



k �g B a



a


a



:



.. Preuve du Th�eor�eme .


Elle consiste �a rendre e�ectives les estimations asymptotiques pr�ec�edentes. On choisit


maintenant



:




 

; 0



0


k = ; ` = : ; B = D


V�eri�ons tout d'ab ord que l'on a bien



max






0


log b


0



+ log log p + 0: ;



0


0


D



B - D



log b:



Puisque B - 0, on a L - , et K - . Le Lemme nous fournit la minoration requise


en ma jorant trivialement







log k - log +



+ �() - 0: :


0



Ma jorant alors - - :, et minorant B - maxf0D


00



; 0g; a




- ; a




- , on constate que


  


le membre de droite de ()


=


     - (:)


  - 0: + p



est


+




- :


- 0



+







log




- (:)




- 00 + : - 0



0 - 0




- :;







0


Y. Bugeaud, M. Laurent


00


tandis que le membre de gauche est - :. La relation ()



est donc satisfaite p our notre



choix de param�etres. Dans ces conditions, il a �et�e �etabli dans le paragraphe : que l'on a


la ma joration







a



log +



p


k �g B a



v (�) - max






p


p  


0


K L ; g D



+ u;



le maximum corresp ondant aux deux alternatives �evo qu�ees ci-dessus. Montrons maintenant


que



n







+ log log p;



u 


a


log p



max



0


log b



a



:



A cet e�et, remarquons que


0




 - B a


  

b


- log


a















+


u



b


a



log b



+ log log p = log



b


a



:



D'autre part, on a u - log b


l'in�egalit�e



= log p puisque p


     


divise b


  

b



. Il su�t donc de v�eri�er que




- + log a



log b




- a



max



log


a


- ea



;


, on a bien log b



vaut p our tout r�eel b




- et a




- : lorsque b




- a



,



et lorsque b




- ea



, on a encore log b




- a



log(b



), puisque


- ) - a log a



:



(log b



)(a




- ) - ( + log a



=a


)(a



Ici, e d�esigne bien sur^ la base du logarithme n�ep erien et non plus l'indice de rami�cation !


On ma jore alors



+










B




- : g B



N = K L - g B


B


0



a



a






k 


a



a



;



D







:



0


Substituant les estimations e�ectu�ees, il vient im�ediatement


pg



v (�) 


B



a



a



:



p 

Formes lin�eaires de logarithmes p-adiques


.. Preuve du Th�eor�eme .


On choisit n


                      


+



0


B = D



max


0



+ log log p + 0: ;



0


log b



; 

~



0







de telle sorte que B - maxf�; - D


~



g. Notant alors



D


 







- ` +


=



il su�t de satisfaire l'in�equation


p


000 ~




- := ` +


k



��



log



k













~


��



()



k `




- k ` 


k 






+



~




p


 


+



= �;


B


~


 

+


 

00



;







liant les param�etres k ; `; �; - p our que la relation ()



soit v�eri��ee ; p ourvu que



log(k `







+ k `� + `� + k + ) - ;


000



auquel cas le dernier terme du membre de droite de ()



est une fonction d�ecroissante



de la variable - au p oint consid�er�e. On notera que ces conditions sont satisfaites par les







avec (�; - ) f ; ; ; 0; g - f ; 0g, ou� k (�; - ) et



quadruplets






k (�; - ); `(�; - ); �; 


`(�; - ) sont d�etermin�es resp ectivement par les deux tableaux suivants:


           - =           - =           - =           - = 0           - =


          - = : : : :0 :


         - = 0 : : : : :0


           - =           - =           - =           - = 0           - =


          - = :0 : : : :


         - = 0 : : : : :



Comme K - K0



:= [k [`� + ] + ], le tableau des minorants K0



s'�ecrit alors:




           - =           - =           - =           - = 0           - =


          - =


         - = 0 0


Il s'ensuit que la quantit�e



+ �(K



)







log k (�; - ) - log +



0


est toujours - 0:. On p eut bien sur^ ra�ner l'�enonc�e du th�eor�eme en rempla�cant la


constante 0: par la quantit�e ci-dessus dont voici la liste des valeurs num�eriques


           - =           - =           - =           - = 0           - =


          - = 0: 0:0 0: 0: 0:


         - = 0 0: 0: 0: 0: 0:


Y. Bugeaud, M. Laurent


0


Le Lemme montre alors que la condition requise B - D



log b est bien satisfaite par le



choix de B e�ectu�e. Il nous su�t de reprendre les estimations du paragraphe .. Ma jorons


maintenant



; u - B a


p


~



B



a





a



0


D







B


 

0



a







:



Il vient alors


v (�)   - max


   - max






(



p


p 

p


p 

p


p 


K L ; g D


~







)



a



+ u


p







a


+



B



a





a



a



+


a



log +


!


~




g B




;


(


~



k �g B a


log


a ;


   

~


- log


;


- ��



g B +


p


+



~


k �g B a



+




- c(�; - )



k  

g B a



avec



:



~





)


+



k



c(�; - ) = max



k











Substituant alors les valeurs num�eriques des param�etres k et l, indiqu�ees ci-dessus p our


chacun des couples (�; - ) consid�er�es, on obtient imm�ediatement le tableau du Th�eor�eme


.


Formes lin�eaires de logarithmes p-adiques


BIBLIOGRAPHIE


[] Y. Amice : Les nombres p-adiques, Presses Universitaires de France ( ).


[] Y. Bugeaud : Minoration e�ective de formes lin�eaires en deux logarithmes p-adiques, �a


para^�tre dans les publications de l'IRMA (Strasb ourg).


[] Dong Ping Ping : Minoration de combinaisons lin�eaires de deux logarithmes p-adiques,


Annales de la Facult�e des Sciences de Toulouse ( ), - .


[] M. Laurent : Linear forms in two logarithms and interp olation determinants, Acta


Arithmetica LXVI. ( ), - .


[] M. Laurent, M. Mignotte, Y. Nesterenko : Formes lin�eaires en deux logarithmes et


d�eterminants d'interp olation, Journal of Number theory (�a para^�tre).


[] J.-P. Serre : Corps lo caux, Hermann ( ).


[] M. Waldschmidt : Fonctions auxiliaires et fonctionnelles analytiques, J. Analyse Math.


( ), - .


[] M. Waldschmidt : Linear indep endence of logarithms of algebraic numb ers, The Institute


of Mathematical Sciences, IMSc. Rep ort ( ).


[ ] Yu Kun Rui : Linear forms in p-adic logarithms, Acta Arithmetica (  ), 0- .


[0] Yu Kun Rui : Linear forms in p-adic logarithms I I, Compositio Math. ( 0),


-.


[] Yu Kun Rui : Linear forms in p-adic logarithms I I I, Compositio Math. ( ),


-.


Yann BUGEAUD


Universit�e Louis Pasteur


Institut de math�ematiques


rue Ren�e Descartes


0 STRASBOURG France


Michel LAURENT


Lab oratoire de Math�ematiques discr�etes,


Avenue de Luminy, Case 0.


MARSEILLE C�edex France


