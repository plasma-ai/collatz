| The Distribution |     |     | of 3x | 1   | Trees |     |     |     |     |     |     |     |
| ---------------- | --- | --- | ----- | --- | ----- | --- | --- | --- | --- | --- | --- | --- |
+
| David Applegate | and | Jeffrey | C. Lagarias |     |     |     |     |     |     |     |     |     |
| --------------- | --- | ------- | ----------- | --- | --- | --- | --- | --- | --- | --- | --- | --- |
CONTENTS
|     |     |     |     |     | Backwardsiterationofthe |     |     |     | functionstartingfromafixed |     |     |     |
| --- | --- | --- | --- | --- | ----------------------- | --- | --- | --- | -------------------------- | --- | --- | --- |
|     |     |     |     |     |                         |     |     | 3 x | + 1                        |     |     |     |
1. Introduction integer producesatreeofpreimagesof . Let denote
|     |     |     |     |     | a   |     |     |     |     | a   | T   | k ( a ) |
| --- | --- | --- | --- | --- | --- | --- | --- | --- | --- | --- | --- | ------- |
2. 3x 1Trees this tree grown to depth , and let (cid:3) denote the pruned
| +   |     |     |     |     |     |     |     | k   |     | T ( a ) |     |     |
| --- | --- | --- | --- | --- | --- | --- | --- | --- | --- | ------- | --- | --- |
3. BranchingProcessModelsfor3x 1Trees tree resulting from the removal of all k nodes .
|     |     | +   |     |     |     |     |     |     |     |     | n (cid:17) | 0 m o d 3 |
| --- | --- | --- | --- | --- | --- | --- | --- | --- | --- | --- | ---------- | --------- |
4. TailProbabilitiesforLeafCountDistributions Wepreviouslycomputedthemaximalandminimalnumberof
|     |     |     |     |     | leaves in |     | for all |     |     | and | all | . Here |
| --- | --- | --- | --- | --- | --------- | --- | ------- | --- | --- | --- | --- | ------ |
5. Applicationto3x 1BranchingProcessModels T (cid:3) ( a ) a 6(cid:17) 0 m o d 3 k (cid:20) 3 0
|     | +   |     |     |     | wecomparethesedatawithpredictionsmadeusingbranching | k   |     |     |     |     |     |     |
| --- | --- | --- | --- | --- | --------------------------------------------------- | --- | --- | --- | --- | --- | --- | --- |
6. AverageLeafCountsandConjectureC
#
|                 |     |     |     |     | processmodelsdesignedtoimitatethegrowthof |     |     |     |     |     |                | trees, |
| --------------- | --- | --- | --- | --- | ----------------------------------------- | --- | --- | --- | --- | --- | -------------- | ------ |
| Acknowledgement |     |     |     |     |                                           |     |     |     |     |     | 3              | x + 1  |
|                 |     |     |     |     | developedin[LagariasandWeiss1992].        |     |     |     |     | We  | deriverigorous |        |
References resultsforthebranchingprocessmodels. Therangeofvariation
|     |     |     |     |     | exhibited | by the |     | trees | appears | significantly |     | narrower |
| --- | --- | --- | --- | --- | --------- | ------ | --- | ----- | ------- | ------------- | --- | -------- |
3 x + 1
|     |     |     |     |     | thanthatofthebranchingprocessmodels. |     |     |     |     |     | Wealsostudythe |     |
| --- | --- | --- | --- | --- | ------------------------------------ | --- | --- | --- | --- | --- | -------------- | --- |
variationinexpectedleaf-countsassociatedtothecongruence
|     |     |     |     |     | classof                     |       | . Thisvariation,whenproperlynormalized, |     |     |                    |     |     |
| --- | --- | --- | --- | --- | --------------------------- | ----- | --------------------------------------- | --- | --- | ------------------ | --- | --- |
|     |     |     |     |     | a                           | m o d | 3 j                                     |     |     |                    |     |     |
|     |     |     |     |     | convergesalmosteverywhereas |       |                                         |     |     | toalimitfunctionon |     |     |
|     |     |     |     |     |                             |       |                                         |     | j ! | 1                  |     |     |
theinvertible3-adicintegers.
|     |     |     |     |     | 1. INTRODUCTION |            |          |           |          |           |           |                 |
| --- | --- | --- | --- | --- | --------------- | ---------- | -------- | --------- | -------- | --------- | --------- | --------------- |
|     |     |     |     |     | T h e w e       | ll- k n o  | w n 3 x  | + 1 p r   | o b le m | c o n c   | e r n s t | h e b e h a v - |
|     |     |     |     |     | io r u n d      | e r it e r | a t io n | o f t h e | 3 x +    | 1 f u n c | t io n T  | : Z 7! Z        |
|     |     |     |     |     | g iv e n b      | y          |          |           |          |           |           |                 |
(
1
|     |     |     |     |     |     |     |     | n   | if  | n (cid:17) | 0 m o d | 2 , |
| --- | --- | --- | --- | --- | --- | --- | --- | --- | --- | ---------- | ------- | --- |
2
|     |     |     |     |     | T   | ( n ) = |     |     |     |     |     |     |
| --- | --- | --- | --- | --- | --- | ------- | --- | --- | --- | --- | --- | --- |
1
|     |     |     |     |     |           |       | 2         | ( 3 n +   | 1 ) if      | n (cid:17) | 1 m o d   | 2 .                |
| --- | --- | --- | --- | --- | --------- | ----- | --------- | --------- | ----------- | ---------- | --------- | ------------------ |
|     |     |     |     |     | T h e 3 x | + 1 C | o n j e c | t u r e a | s s e r t s | t h a t ,  | f o r e a | c h n (cid:21) 1 , |
( k )
|     |     |     |     |     | s o m e it         | e r a t e    | T ( n            | ) e q u       | a ls 1 ;  | it h a     | s n o w       | b e e n v e r -       |
| --- | --- | --- | --- | --- | ------------------ | ------------ | ---------------- | ------------- | --------- | ---------- | ------------- | --------------------- |
|     |     |     |     |     | i(cid:12) e d f o  | r a ll n     | < 5 : 6          | (cid:2) 1 0 1 | 3 [ L e   | a v e n s  | a n d V       | e r m e u le n        |
|     |     |     |     |     | 1 9 9 2 ] .        | F o r e a    | c h n            | w e c a       | ll t h e  | m in im    | a l k         | s u c h t h a t       |
|     |     |     |     |     | ( k )              |              |                  |               |           |            |               |                       |
|     |     |     |     |     | T ( n )            | = 1          | t h e t          | o t a l s t   | o p p i n | g t i m    | e o f n       | a n d d e -           |
|     |     |     |     |     | n o t e it         | (cid:27) ( n | ) , le t t       | in g (cid:27) | ( n ) =   | 1 if       | it is         | o t h e r w is e      |
|     |     |     |     |     |                    | 1            |                  | 1             |           |            |               |                       |
|     |     |     |     |     | u n d e (cid:12) n | e d .        |                  |               |           |            |               |                       |
|     |     |     |     |     | T h e              | 3 x +        | 1 f u n          | c t io n      | is a d    | e t e r m  | in is t ic    | p r o c e s s         |
|     |     |     |     |     | t h a t a p        | p a r e n    | t ly e x         | h ib it s     | p s e u   | d o r a n  | d o m         | b e h a v io r .      |
|     |     |     |     |     | I t h a s b        | e e n e x    | t e n s iv       | e ly s t      | u d ie d  | ; s e e t  | h e s u       | r v e y s [ L a -     |
|     |     |     |     |     | g a r ia s         | 1 9 8 5 ;    | M (cid:127)u lle | r 1 9 9 1     | ] . O n   | e a p p    | r o a c h     | t o q u a n -         |
|     |     |     |     |     | t if y it s        | a p p a r    | e n t p          | s e u d o     | r a n d o | m n e s    | s is t o      | c o n s id e r        |
|     |     |     |     |     |                    |              |                  |               |           |            | c(cid:13) A K | P e t e r s , L t d . |
|     |     |     |     |     |                    |              |                  |               | 1 0       | 5 8 -6 4 5 | 8 / 9 6 $ 0   | .5 0 p e r p a g e    |

194 ExperimentalMathematics,Vol.4(1995),No.3
|     |     |     |     |     |     |     |     |     | ( (cid:11) k | )   |
| --- | --- | --- | --- | --- | --- | --- | --- | --- | ------------ | --- |
p r o b a b ilis t ic m o d e ls f o r it s b e h a v io r o n a \ r a n d o m " t o a p p r o x im a t e t h e d is t r ib u t io n o f T ( n 0 ) o n ly
in p u t , a n d t h e n t o c o m p a r e m o d e l p r e d ic t io n s w it h f o r (cid:11) (cid:20) 1 , e m p ir ic a lly it is f o u n d t h a t t h e a p -
e m p ir ic a l d a t a . A n y s y s t e m a t ic d is c r e p a n c ie s o r p r o x im a t io n s e e m s g o o d a ll t h e w a y u p t o (cid:11) =
|     |     |     |     |     |     | 1 4 | (cid:0) 1 : |     |     |     |
| --- | --- | --- | --- | --- | --- | --- | ----------- | --- | --- | --- |
s i m ila r it ie s u n c o v e r e d m a y p r o v e h e lp f u l in e v e n - ( lo g ) = 6 : 9 5 2 1 2 . F u r t h e r m o r e t h e a g r e e m e n t
2 3
t u a lly e s t a b lis h in g r ig o r o u s r e s u lt s . w it h t h e c e n t r a l lim it a p p r o x im a t io n ( 1 . 1 ) is a ls o
W e n o w r e v ie w s e v e r a l p r o b a b ilis t ic m o d e ls f o r r e a s o n a b ly g o o d . T h u s t h is r a n d o m w a lk m o d e l
t h e 3 x + 1 it e r a t io n . C o n s id e r t a k in g in p u t v a lu e s n a p p e a r s t o a c c u r a t e ly d e s c r ib e \ a v e r a g e " t r a j e c t o -
k
d r a w n f r o m t h e u n if o r m d is t r ib u t io n U 2 k o n [ 1 ; 2 ] , r ie s o f 3 x + 1 it e r a t e s .
a n d e x a m in e t h e in d u c e d p r o b a b ilit y d is t r ib u t io n L a g a r ia s a n d W e is s [ 1 9 9 2 ] h a v e in t r o d u c e d t w o
( j )
o n T ( n ) , f o r 1 (cid:20) j (cid:20) [ (cid:11) k ] , f o r a (cid:12) x e d p o s it iv e (cid:11) . t y p e s o f p r o b a b ilis t ic m o d e ls in t e n d e d t o s im u la t e
O n e c a n r ig o r o u s ly p r o v e t h a t , w h e n 0 < (cid:11) (cid:20) 1 , \ e x t r e m e " t r a j e c t o r ie s o f 3 x + 1 it e r a t e s , t h a t is ,
t h e s u c c e s s iv e it e r a t e s t h o s e a t t a in in g t h e la r g e s t v a lu e o f t h e q u a n t it y
k
(cid:16) [(cid:11) k ] (cid:17) (cid:27) ( n ) = lo g n f o r a ll n 2 [ 1 ; 2 ] . T h e (cid:12) r s t o f t h e s e
|     |     | T ( | n ) | T ( n ) |     | 1   |     |     |     |     |
| --- | --- | --- | --- | ------- | --- | --- | --- | --- | --- | --- |
lo g ; : : : ; lo g m o d e ls is ( t h e a d d it iv e c o u n t e r p a r t o f ) a r e p e a t e d
|     |     | n   |     | n   |     |     |     |     |     |     |
| --- | --- | --- | --- | --- | --- | --- | --- | --- | --- | --- |
k
|          |              |            |                |                     |                       | m u lt ip    | lic a t iv e r a | n d o m w a lk  | , w h ic h t a k       | e s 2 e n -            |
| -------- | ------------ | ---------- | -------------- | ------------------- | --------------------- | ------------ | ---------------- | --------------- | ---------------------- | ---------------------- |
| b e h a  | v e e x a c  | t ly lik e | t h e t r a    | j e c t o r y o f a | r a n d o m w a lk    |              |                  |                 |                        |                        |
|          |              |            |                |                     |                       | t ir e ly in | d e p e n d e n  | t m u lt ip lic | a t iv e r a n d o m   | w a lk s a s           |
| t h a t  | t a k e s i. | i. d . (   | in d e p e n d | e n t , id e n t ic | a lly d is t r ib -   |              |                  |                 |                        |                        |
|          |              |            |                |                     |                       | a b o v e ,  | w it h t h e     | n - t h s u c h | w a lk ! n s t a       | r t in g f r o m       |
|          |              |            | 3              | 1                   |                       |              |                  |                 |                        |                        |
| u t e d  | ) s t e p s  | o f s iz e | lo g 2 o       | r lo g 2 w it h     | e q u a l p r o b -   |              |                  |                 |                        |                        |
|          |              |            |                |                     |                       | X 0 = n      | . A n a n a      | lo g o u s m o  | d e l s t a t is t ic  | (cid:13) k t o c o n - |
| a b ilit | y [ L a g    | a r ia s 1 | 9 8 5 , x 2    | ] . T h is s u g g  | e s t s t h a t t h e |              |                  |                 |                        |                        |
|          |              |            |                |                     |                       | s id e r is  | t h e m a x im   | u m v a lu e    | o f (cid:27) ( n ; ! ) | = lo g n o v e r       |
1 n
| e v o lu | t io n o f | 3 x +     | 1 f u n c t io | n it e r a t e s | c a n b e m o d - |                 | k                |                |                           |                 |
| -------- | ---------- | --------- | -------------- | ---------------- | ----------------- | --------------- | ---------------- | -------------- | ------------------------- | --------------- |
|          |            |           |                |                  |                   | 1 (cid:20) n    | (cid:20) 2 . F o | r t h is m o d | e l, t h e a u t h o      | r s s h o w e d |
| e lle d  | b y a      | m u lt ip | lic a t iv e   | r a n d o m w a  | lk , in w h ic h  |                 |                  |                |                           |                 |
|          |            |           |                |                  |                   | t h a t w       | it h p r o b a b | ilit y o n e t | h e v a lu e s (cid:13) k | t e n d t o a   |
| f r o m  | a n in     | it ia l p | o in t X       | o n e m u lt ip  | lie s b y s u c - |                 |                  |                |                           |                 |
|          |            |           | 0              |                  |                   | lim it (cid:13) | a s k !          | 1 ; in s y m   | b o ls ,                  |                 |
R W
| c e s s iv | e i. i. d | . r a n d | o m v a r ia | b le s X t a k | in g t h e v a l- |     |     |     |     |     |
| ---------- | --------- | --------- | ------------ | -------------- | ----------------- | --- | --- | --- | --- | --- |
i
|     | 3   | 1   |     | 1   |     |     |     | (cid:27) ( n ; ! | )   |     |
| --- | --- | --- | --- | --- | --- | --- | --- | ---------------- | --- | --- |
u e s a n d w it h p r o b a b il it y e a c h , t o o b t a in 1 n
|         | 2       | 2         |     | 2   |     |     | lim | s u p    | = (cid:13) R W |     |
| ------- | ------- | --------- | --- | --- | --- | --- | --- | -------- | -------------- | --- |
|         |         |           |     |     |     |     | n ! | 1 lo g n |                |     |
| Y j : = | X 0 X 1 | : : : X j | .   |     |     |     |     |          |                |     |
S u c h a m o d e l w a s (cid:12) r s t c o n s id e r e d in [ C r a n d a ll :
|         |             |            |              |                       |                       | w it h p r  | o b a b ilit y  | o n e , w h e r e       | (cid:13) R W = 4 1 : 6 7 | 7 6 4 7 is t h e |
| ------- | ----------- | ---------- | ------------ | --------------------- | --------------------- | ----------- | --------------- | ----------------------- | ------------------------ | ---------------- |
| 1 9 7 8 | ] , a n d   | in m o     | r e d e t a  | il in [ R a w s       | t h o r n e 1 9 8 5 ; |             |                 |                         |                          |                  |
|         |             |            |              |                       |                       | s o lu t io | n o f a c e r t | a in t r a n s c e      | n d e n t a l e q u a    | t io n . T h is  |
| W a g   | o n 1 9 8 5 | ] . T h    | e a n a lo g | u e in t h is         | m o d e l o f t h e   |             |                 |                         |                          |                  |
|         |             |            |              |                       |                       | m o d e l   | h a s t h e d e | (cid:12) c ie n c y t h | a t it a s s u m e       | s in d e p e n - |
| s t o p | p in g t im | e (cid:27) | ( X ) is     | t h e s t a t is t ic | (cid:27) ( X ; ! )    |             |                 |                         |                          |                  |
1 0 1 0 d e n c e o f t r a j e c t o r ie s f o r d i(cid:11) e r e n t s t a r t in g v a lu e s
| t h a t | f o r a r     | a n d o m   | w a lk !   | s t a r t in g f r | o m X 0 g iv e s |              |                  |                  |                     |                      |
| ------- | ------------- | ----------- | ---------- | ------------------ | ---------------- | ------------ | ---------------- | ---------------- | ------------------- | -------------------- |
|         |               |             |            |                    |                  | n 0 a n d    | n 1 . T h is     | is n o t t r u e | o f 3 x + 1 t r     | a j e c t o r ie s : |
| t h e   | s m a lle s t | v a lu e    | o f J s u  | c h t h a t Y J <  | 1 . F o r t h is |              |                  |                  |                     |                      |
|         |               |             |            |                    |                  | t h e y m    | u s t c o a le s | c e , s in c e ( | e m p ir ic a lly ) | a ll t r a j e c -   |
| m o d   | e l t h e e   | x p e c t e | d v a lu e | is                 |                  |              |                  |                  |                     |                      |
|         |               |             |            |                    |                  | t o r ie s r | e a c h 1 .      |                  |                     |                      |
1 4 (cid:0) 1 T h e s e c o n d t y p e o f s t o c h a s t ic m o d e l o f [ L a g a r ia s
|     | E [ (cid:27) | 1 ( X 0 ; | ! ) ] = ( | 2 lo g 3 ) lo g | X 0 : |         |                  |                  |                      |                 |
| --- | ------------ | --------- | --------- | --------------- | ----- | ------- | ---------------- | ---------------- | -------------------- | --------------- |
|     |              |           |           |                 |       | a n d W | e is s 1 9 9 2 ] | is a b r a n c h | in g p r o c e s s m | o d e l t h a t |
R e c e n t ly B o r o v k o v a n d P f e if e r [ 1 9 9 3 ] g a v e a r e - m im ic s b a c k w a r d s it e r a t io n o f t h e 3 x + 1 f u n c t io n ,
(cid:12) n e d a n a ly s is s h o w in g t h a t (cid:27) 1 ( X 0 ; ! ) o b e y s a c e n - a n d t h a t e x p lic it ly in c lu d e s d e p e n d e n c ie s a m o n g
| t r a l | lim it t h | e o r e m | , t h a t is | , t h e s c a le d   | v a r i a b le s |               |                  |                    |                     |                |
| ------- | ---------- | --------- | ------------ | -------------------- | ---------------- | ------------- | ---------------- | ------------------ | ------------------- | -------------- |
|         |            |           |              |                      |                  | t r a j e c t | o r ie s . B a c | k w a r d s it e r | a t io n o f t h e  | 3 x + 1 m a p  |
|         |            |           |              |                      |                  | is m u lt     | ip le - v a lu e | d ; g iv e n a n   | in it ia l v a lu e | a , it p r o - |
|         |            |           | (cid:27) ( X | ; ! ) (cid:0) c lo g | X (1.1)          |               |                  |                    |                     |                |
|         |            |           | 1 0          | 1                    | 0                |               |                  |                    |                     |                |
^(cid:27) 1 ( X 0 ; ! ) : = ; d u c e s a t r e e T ( a ) o f p r e im a g e s o f a . T h e b r a n c h in g
|     |     |     | c (         | lo g X ) 1 = 2 |         |               |            |                   |                     |                 |
| --- | --- | --- | ----------- | -------------- | ------- | ------------- | ---------- | ----------------- | ------------------- | --------------- |
|     |     |     | 2           | 0              |         |               |            |                   |                     |                 |
|     |     |     |             |                |         | p r o c e s s | m o d e ls | c o n s t r u c t | \ r a n d o m " t r | e e s w h o s e |
|     |     | 1   | 4 (cid:0) 1 |                | 3 = 2 1 |               |            |                   |                     |                 |
in w h ic h c 1 = ( 2 lo g 3 ) a n d c 2 = c 1 ( 2 lo g 3 ) , s t r u c t u r e s im it a t e t h e s t r u c t u r e o f a 3 x + 1 t r e e
h a v e d is t r ib u t i o n c o n v e r g in g t o t h e u n it n o r m a l g r o w n f r o m a \ r a n d o m " s t a r t in g p o in t a . L a g a r ia s
j
d is t r ib u t io n N ( 0 ; 1 ) a s X 0 ! 1 . A lt h o u g h t h is a n d W e is s p r e s e n t e d a n in (cid:12) n it e f a m ily B [ 3 ] , f o r
m o d e l w it h n 0 d r a w n f r o m U 2 k is r ig o r o u s ly p r o v e d j = 0 ; 1 ; 2 ; : : :, o f in c r e a s in g ly r e (cid:12) n e d b r a n c h in g

|     |     |     |     |     |     |     | ApplegateandLagarias:TheDistributionof3x |     |     |     |     | 1Trees | 195 |
| --- | --- | --- | --- | --- | --- | --- | ---------------------------------------- | --- | --- | --- | --- | ------ | --- |
+
(cid:3)
p r o c e s s m o d e ls , a n d p r o v e d t h a t f o r t h e s e m o d - n o d e s a n d s t u d y a \ p r u n e d " t r e e T k ( a ) c o n s is t in g
e ls a n a n a lo g u e o f t h e a s y m p t o t ic a lly la r g e s t v a lu e o f n o d e s n 6(cid:17) 0 m o d 3 . F ig u r e 1 p r e s e n t s s o m e
o f (cid:27) ( n ) = lo g n a s n ! 1 is a lm o s t s u r e ly a c o n - e x a m p le s o f T ( a ) a n d T (cid:3) ( a ) .
| 1   |     |     |     |     |     |     |     |     | k   |     | k   |     |     |
| --- | --- | --- | --- | --- | --- | --- | --- | --- | --- | --- | --- | --- | --- |
(cid:3)
s t a n t (cid:13) B P , w h ic h c o in c id e s w it h t h e (cid:13) R W o f t h e p r e - W e s a y t h a t t w o p r u n e d 3 x + 1 t r e e s T ( a ) a n d
k
(cid:3)
c e d in g p a r a g r a p h . F in a lly t h e y o b s e r v e d t h a t t h e T k ( b ) h a v e t h e s a m e s t r u c t u r e if t h e y a r e is o m o r -
e x i s t in g e m p ir ic a l d a t a f o r e x t r e m a l t r a j e c t o r ie s o f p h ic a s r o o t e d t r e e s b y a n is o m o r p h is m t h a t p r e -
1 3
t h e 3 x + 1 f u n c t io n , c o m p u t e d u p t o 5 : 6 (cid:2) 1 0 in s e r v e s n o d e la b e ls m o d u lo 2 . S in c e t h e n o d e la b e l
[ L e a v e n s a n d V e r m e u le n 1 9 9 2 ] , is c o n s is t e n t w it h n m o d 2 is d e t e r m in e d b y w h e t h e r t h e lo w e r - le v e l
t h e p r e d ic t io n s m a d e b y t h e s e t w o t y p e s o f m o d - n o d e T ( n ) t h a t it c o m e s f r o m is 1 n o r 1 ( 3 n + 1 ) ,
|     |     |     |     |     |     |     |     |     |     |     |     | 2 2 |     |
| --- | --- | --- | --- | --- | --- | --- | --- | --- | --- | --- | --- | --- | --- |
e ls . t h e c o n g r u e n c e c la s s e s n m o d 3 a n d T ( n ) m o d 9
T h is p a p e r s t u d ie s e x t r e m a l p r o p e r t ie s o f e n s e m - s u (cid:14) c e t o d e t e r m in e n m o d 2 . F r o m t h is , it e a s ily
(cid:3)
b le s o f 3 x + 1 t r e e s o f d e p t h k . A 3 x + 1 t r e e T k ( a ) is f o llo w s t h a t t h e s t r u c t u r e o f T k ( a ) is c o m p le t e ly d e -
k + 1
a r o o t e d , la b e le d t r e e o f d e p t h k , r e p r e s e n t in g t h e t e r m in e d b y a m o d 3 . C o n s e q u e n t ly t h e r e a r e
|     |     | (cid:0) j |     |     |     |     |     |     | k   |     |     |     | (cid:3) |
| --- | --- | --------- | --- | --- | --- | --- | --- | --- | --- | --- | --- | --- | ------- |
in v e r s e it e r a t e s T ( a ) f o r 0 (cid:20) j (cid:20) k . T h e in v e r s e a t m o s t 2 (cid:1) 3 d is t in c t p r u n e d t r e e s t r u c t u r e s T k ( a ) .
(cid:0) 1
m a p T ( n ) is m u lt iv a lu e d : T h e a c t u a l n u m b e r R ( k ) o f d is t in c t t r e e s t r u c t u r e s
|     |     |     |     |     |     |     | is  | s m a lle | r b u t s t ill | g r o w s | e x p o n | e n t ia lly . |     |
| --- | --- | --- | --- | --- | --- | --- | --- | --------- | --------------- | --------- | --------- | -------------- | --- |
(
(cid:0) 1 f 2 n g if n (cid:17) 0 o r 1 m o d 3 , W e s t u d y t h e e x t r e m e ( m a x im u m a n d m in im u m )
T ( n ) =
|     |     | 1   |     |     |     |     |     |     | +   |     | (cid:0) |     |     |
| --- | --- | --- | --- | --- | --- | --- | --- | --- | --- | --- | ------- | --- | --- |
f 2 n ; ( 2 n (cid:0) 1 ) g if n (cid:17) 2 m o d 3 . le a f c o u n t s N ( k ) a n d N ( k ) f o r t h e e n s e m b le o f
3
|     |     |     |     |     |     |     | a ll | s u c h | t r e e s o f d | e p t h k | . I n S e | c t io n 2 w e | p r e s e n t |
| --- | --- | --- | --- | --- | --- | --- | ---- | ------- | --------------- | --------- | --------- | -------------- | ------------- |
T h e r o o t n o d e a is a t d e p t h 0 , a n d a n o d e la b e le d e m p ir ic a l d a t a f o r a ll k (cid:20) 3 0 , w h ic h a p p e a r e d in
n a t le v e l l o f t h e t r e e is c o n n e c t e d b y a n e d g e [ A p p le g a t e a n d L a g a r ia s 1 9 9 5 a ] . T h e s e d a t a s u g -
t o a n o d e la b e le d T ( n ) a t le v e l l (cid:0) 1 o f t h e t r e e . g e s t t w o c o n j e c t u r e s c o n c e r n in g t h e a s y m p t o t ic b e -
( W e a d o p t a c o n v e n t io n o f \ u n r o llin g " a n y c y c le s h a v io r o f t h e e x t r e m e le a f c o u n t s a s k ! 1 , w h ic h
u n d e r T , s o t h a t t h e s a m e n o d e la b e l m a y a p p e a r w e c a ll C o n j e c t u r e C a n d t h e ( s t r o n g e r ) C o n j e c -
| a t d i(cid:11) e r | e n t le v | e ls o f t h | e t r e e if | a c y c le is | p r e s e n t | , a s | t u | r e C # | .   |     |     |     |     |
| ------------------- | ---------- | ------------ | ------------ | ------------- | ------------- | ----- | --- | ------- | --- | --- | --- | --- | --- |
(cid:0) 1
in F ig u r e 1 . ) T h e f o r m u la a b o v e f o r T ( n ) r e v e a ls W e n e x t a s k : H o w w e ll d o r e p e a t e d t r ia ls o f t h e
t h a t t h e n o d e s la b e le d n (cid:17) 0 m o d 3 g iv e r is e o n ly b r a n c h in g p r o c e s s m o d e ls o f [ L a g a r ia s a n d W e is s
0
t o a lin e a r c h a in o f n o d e s la b e le d n (cid:17) 0 m o d 3 a t 1 9 9 2 ] r e p r o d u c e t h e s e e m p ir ic a l 3 x + 1 d a t a ? W e
j
h ig h e r le v e ls . I t is c o n v e n ie n t t o r e m o v e a ll s u c h n o t e t h a t o n ly t h e m o d e ls B [ 3 ] f o r j (cid:21) 2 c a n b e
|     |     | 1 6 s      | s 5     | s 4 s 1    |     | 6 4 | s 2 | 0 s | s 6 |     | 6 4 s | 2 0 s |     |
| --- | --- | ---------- | ------- | ---------- | --- | --- | --- | --- | --- | --- | ----- | ----- | --- |
|     |     |            | (cid:0) | (cid:0)    |     |     |     |     |     |     |       |       |     |
|     |     | (cid:0)    |         | (cid:0)    |     |     |     |     |     |     |       |       |     |
|     |     | 8 s(cid:0) |         | (cid:0)s 2 |     | 3 2 | s 1 | 0 s | s 3 |     | 3 2 s | 1 0 s |     |
(cid:0)
(cid:0)
|     |     | s   |         | s   |     |     | s   | (cid:0)s i |     |     | s   | s i     |     |
| --- | --- | --- | ------- | --- | --- | --- | --- | ---------- | --- | --- | --- | ------- | --- |
|     |     | 4   | (cid:8) | 1   |     | 1 6 |     | 5          |     |     | 1 6 | 5       |     |
|     |     |     | (cid:8) |     |     |     |     | (cid:0)    |     |     |     | (cid:0) |     |
(cid:8)
|     |     |     | (cid:8) |     |     |     | (cid:0) |     |     |     | (cid:0) |     |     |
| --- | --- | --- | ------- | --- | --- | --- | ------- | --- | --- | --- | ------- | --- | --- |
(cid:8)
|     |     | s(cid:8) |     |     |     |     | (cid:0) s |     |     |     | s (cid:0) |     |     |
| --- | --- | -------- | --- | --- | --- | --- | --------- | --- | --- | --- | --------- | --- | --- |
|     |     | 2        |     |     |     | 8   |           |     |     |     | 8         |     |     |
|     |     | 1 s      |     |     |     | 4   | s         |     |     |     | 4 s       |     |     |
(cid:3)
|     |     |     | ( i) T 5 ( 1 | )   |     |     | ( ii) | T 5 ( 4 ) |     |     | ( iii) T | ( 4 ) |     |
| --- | --- | --- | ------------ | --- | --- | --- | ----- | --------- | --- | --- | -------- | ----- | --- |
5
FIGURE1.
3 x + 1 t r e e s T ( a ) a n d \ p r u n e d " 3 x + 1 t r e e T (cid:3) ( a ) . N o d e s n (cid:17) 5 m o d 9 a r e c ir c le d t o in d ic a t e t h a t
|     |     |     | k   |     |     |     | k   |     |     |     |     |     |     |
| --- | --- | --- | --- | --- | --- | --- | --- | --- | --- | --- | --- | --- | --- |
(cid:0) 1
t h e y h a v e a p r e im a g e T ( n ) (cid:17) 0 m o d 3 , a n d n o d e s n (cid:17) 0 m o d 3 a r e in d ic a t e d w it h a s q u a r e .

196 ExperimentalMathematics,Vol.4(1995),No.3
r e a s o n a b le m o d e ls . T h e m o d e ls B [ 1 ] a n d B [ 3 ] w e r e d o n o t b e h a v e a s r a n d o m ly a s p o s s ib le s u b j e c t t o
a l r e a d y s h o w n in [ L a g a r ia s a n d W e is s 1 9 9 2 , x 6 ] \ o b v io u s " c o n s t r a in t s .
t o f a il t o a s s ig n t h e c o r r e c t d is t r ib u t io n o f r e s id u e S e c t io n 6 r e t u r n s t o t h e s t u d y o f e x t r e m a l le a f
c la s s e s m o d 3 t o t h e n o d e la b e ls . B e s id e s t h is , a n d c o u n t s . W e s t u d y t h e a v e r a g e n u m b e r o f le a v e s
(cid:3)
m o r e im p o r t a n t ly , B [ 1 ] a n d B [ 3 ] d o n o t p o s s e s s in p r u n e d t r e e s T k ( a ) , u n d e r t h e r e s t r ic t io n a (cid:17) l
t h e f o llo w in g \ s t r ic t b r a n c h in g " p r o p e r t y o f p r u n e d m o d 3 j , w it h l 6(cid:17) 0 m o d 3 . T h is a m o u n t s t o
3 x + 1 t r e e s : e v e r y p r u n e d 3 x + 1 t r e e b r a n c h e s a f t e r s p e c if y in g t h e b r a n c h in g s t r u c t u r e o f t h e (cid:12) r s t j
(cid:3)
a t m o s t f o u r s t e p s f r o m a n y n o d e . B [ 1 ] a n d B [ 3 ] le v e ls o f t h e t r e e T k ( a ) . W e p r o v e t h a t t h is e x -
c a n p r o d u c e t r e e s h a v in g a r b it r a r ily lo n g c h a in s o f p e c t e d v a lu e is a s y m p t o t ic t o W [ l m o d 3 j ] ( 4 ) k a s
3
j
n o d e s w it h n o b r a n c h in g . k ! 1 , w h e r e W [ l m o d 3 ] is a n e x p lic it ly c o m -
A s f a r a s o n e c a n t e ll, a ll t h e b r a n c h in g p r o c e s s p u t a b le v a lu e ( T h e o r e m 6 . 1 ) . T h e v a r ia t io n in
|     | j   |     |     |     |     | j   |     |     |     |
| --- | --- | --- | --- | --- | --- | --- | --- | --- | --- |
m o d e ls B [ 3 ] f o r j (cid:21) 2 p r o v id e r e a s o n a b le im it a - W [ l m o d 3 ] a p p e a r s t o a c c o u n t f o r n e a r ly a ll o f
t i o n s o f t h e 3 x + 1 t r e e s . T h e r e f o r e in S e c t io n 3 w e t h e v a r ia t io n in le a f s iz e s , a n d w e c o n j e c t u r e t h a t
| s t u d y t | h e s im p le s | t o f t h e s e | m o d e ls , w h | ic h is B [ 9 ] . |     |         |                   |     |     |
| ----------- | --------------- | --------------- | ---------------- | ----------------- | --- | ------- | ----------------- | --- | --- |
|             |                 |                 |                  |                   |     | (cid:0) | (cid:1) (cid:0) k |     |     |
|             |                 |                 |                  |                   |     | 4       | +                 |     | j   |
W e p r e s e n t d a t a f o r k (cid:20) 3 0 o n t h e e x p e c t e d v a lu e lim s u p 3 N ( k ) = s u p W [ l m o d 3 ] ;
|             |                |                   |                   |                  |     | k ! 1 |     | l;j |     |
| ----------- | -------------- | ----------------- | ----------------- | ---------------- | --- | ----- | --- | --- | --- |
| o f e x t r | e m e le a f c | o u n t s f o r a | \ r e p e a t e d | b r a n c h in g |     |       |     |     |     |
(cid:0) (cid:1)
|     |     |     |     |     |     | 4   | (cid:0) k (cid:0) |     | j   |
| --- | --- | --- | --- | --- | --- | --- | ----------------- | --- | --- |
p r o c e s s " m o d e l t h a t t a k e s R ( k ) in d e p e n d e n t t r i- lim in f N ( k ) = in f W [ l m o d 3 ] :
|              |                 |                  |                   |                    |     | k ! 1 3 |     | l;j |     |
| ------------ | --------------- | ---------------- | ----------------- | ------------------ | --- | ------- | --- | --- | --- |
| a l s u s in | g t h e b r a n | c h in g p r o c | e s s B [ 9 ] . ( | R e c a ll t h a t |     |         |     |     |     |
R ( k ) is t h e n u m b e r o f d is t in c t t r e e s t r u c t u r e s o f j
|                 |                  |                   |                         |                      | W e      | s h o w ( T h e     | o r e m 6 . 3 )      | t h a t W [ l m          | o d 3 ] in t e r -        |
| --------------- | ---------------- | ----------------- | ----------------------- | -------------------- | -------- | ------------------- | -------------------- | ------------------------ | ------------------------- |
| d e p t h k     | . ) T h e s e e  | x p e c t e d v a | lu e s f o r k (cid:20) | 3 0 a p p e a r      |          |                     |                      |                          |                           |
|                 |                  |                   |                         |                      | p o la t | e s t o a f u n     | c t io n W 1 (       | l ) d e (cid:12) n e d a | lm o s t e v e r y -      |
| c o n s is t    | e n t w it h C   | o n j e c t u r e | C , b u t e x h         | ib it la r g e r     |          |                     |                      |                          |                           |
|                 |                  |                   |                         |                      | w h e r  | e o n t h e in      | v e r t ib le 3 - a  | d ic in t e g e r        | s                         |
| v a r ia b ilit | y t h a n t      | h a t e m p ir ic | a lly o b s e r         | v e d f o r t h e    |          |                     |                      |                          |                           |
| 3 x + 1         | d a t a u p t o  | k (cid:20) 3 0 .  |                         |                      |          | (cid:2)             |                      |                          |                           |
|                 |                  |                   |                         |                      |          | Z 3 = f             | l 2 Z 3 : l (cid:17) | 1 o r 2 m o              | d 3 g :                   |
| I n S           | e c t io n s 4 a | n d 5 w e p       | r e s e n t t h e       | o r e t ic a l r e - |          |                     |                      |                          |                           |
| s u lt s a      | b o u t b r a n  | c h in g p r o c  | e s s m o d e ls        | . F ir s t , in      |          |                     |                      |                          |                           |
|                 |                  |                   |                         |                      | W e      | c o n j e c t u r e | t h a t W 1 ( l      | ) is w e ll- d           | e (cid:12) n e d o n a ll |
(cid:2)
S e c t io n 4 w e p r o v e a r e s u lt e s t a b lis h in g f o r a la r g e o f Z a n d is c o n t in u o u s a n d n o n z e r o . N u m e r ic a l
3
j
c la s s o f b r a n c h in g p r o c e s s e s t h a t t h e r e is a d o u b le - e v id e n c e c o n c e r n in g W [ l m o d 3 ] s e e m s t o s u p p o r t
#
e x p o n e n t ia l d r o p o (cid:11) o f t a il p r o b a b ilit ie s f o r v a lu e s C o n j e c t u r e C .
o f lo g N ( k ) , w h e r e N ( k ) is t h e n u m b e r o f le a v e s W e r e m a r k t h a t G . W ir s c h in g [ 1 9 9 4 ; 1 9 9 5 ] h a s
(cid:2)
a t d e p t h k o f t h e p r o c e s s . S u c h r e s u lt s a r e \ f o lk - r e c e n t ly in t r o d u c e d o t h e r f u n c t io n s o n Z a s s o c i-
3
lo r e " , a n d w e a r e in d e b t e d t o R o b in P e m a n t le f o r a t e d t o b a c k w a r d s it e r a t io n o f t h e 3 x + 1 m a p p in g .
| s u g g e s t | in g t h e m e | t h o d u s e d | t o p r o v e T h | e o r e m 4 . 1 . |       |               |                |                 |                      |
| ------------- | -------------- | --------------- | ----------------- | ----------------- | ----- | ------------- | -------------- | --------------- | -------------------- |
|               |                |                 |                   |                   | W e d | o n o t k n o | w if t h e r e | is a n y r e la | t io n b e t w e e n |
T h e n , in S e c t io n 5 w e p r o v e t h a t t h e a n a lo g u e o f t h e s e f u n c t io n s a n d t h e f u n c t io n W .
1
| C o n j e c | t u r e C is t r | u e f o r a r e | p e a t e d b r a n | c h in g p r o - |     |     |     |     |     |
| ----------- | ---------------- | --------------- | ------------------- | ---------------- | --- | --- | --- | --- | --- |
c e s s m o d e l u s in g B [ 9 ] . W e (cid:12) n a lly p r o v e t h a t t h e 2. 3x 1TREES
|            |                   | #              |                    |                    |     | +   |     |     |     |
| ---------- | ----------------- | -------------- | ------------------ | ------------------ | --- | --- | --- | --- | --- |
| a n a lo g | u e o f C o n j e | c t u r e C is | f a ls e f o r t h | is r e p e a t e d |     |     |     |     |     |
b r a n c h in g p r o c e s s m o d e l. I n s t u d y in g 3 x + 1 t r e e s w e f o llo w [ A p p le g a t e a n d
T h u s w e h a v e u n c o v e r e d a d i(cid:11) e r e n c e b e t w e e n t h e L a g a r ia s 1 9 9 5 a ] . A s s ig n t o e a c h a 6(cid:17) 0 m o d 3 t h e
(cid:3)
3 x + 1 e m p ir ic a l d a t a a n d t h e b r a n c h in g p r o c e s s p r u n e d t r e e T ( a ) o f d e p t h k w h o s e r o o t n o d e is
k
m o d e l: t h e e x t r e m e le a f c o u n t s t a t is t ic s f o r t h e la b e le d a a n d w h o s e o t h e r v e r t ic e s a t d e p t h j f o r
a c t u a l 3 x + 1 p r o b le m a p p e a r t o h a v e a s ig n i(cid:12) c a n t ly 1 (cid:20) j (cid:20) k c o r r e s p o n d t o la b e ls in t h e s e t f n : n 6(cid:17) 0
( j )
n a r r o w e r r a n g e t h a n t h a t g iv e n b y t h e b r a n c h in g m o d 3 a n d T ( n ) = a g . E a c h n o d e la b e le d n a t
p r o c e s s m o d e ls . T h is s e e m s t o b e t h e (cid:12) r s t e v id e n c e le v e l j is c o n n e c t e d t o t h a t la b e le d T ( n ) a t le v e l
f o u n d in d ic a t in g t h a t t h e 3 x + 1 f u n c t io n it e r a t e s j (cid:0) 1 : s e e F ig u r e 2 . T h e b r a n c h in g s t r u c t u r e o f t h e

ApplegateandLagarias:TheDistributionof3x
+
1Trees 197
( i) T
(cid:3)
5 ( 7
2
1
)
2
1
5
2
1
a
4
2
6
8
4
7
t t
s
s
(cid:0)s
s
hs
s
a in
(cid:0)
s
(cid:0)
N
s
s
(cid:0)
7
3
4
7
( 5 ) = 2
2 3
s
@
@
3
@
5
(
s
s
@
ii)
@
5
T
@
3
(cid:3)
5 (
hs
s
s
@
2
@
0
8
4
2
)
@
0
0
0
a t
s
hs
s
s
s
(cid:0)s
t a
(cid:0)
in
(cid:0)
s
s
sh
s
s(cid:0)
s
N
(cid:0)
2 6
1 3
+
(cid:0)
( 5
sh
s
s(cid:0)
)
1
=
(cid:0)
7
(cid:0)
8
s
s(cid:0)
1
(cid:0)
1
(cid:0)
s
7
FIGURE 2.
p
v
k
N
N
T
t
m
p r e im
r u n e d
a lu e a
L e t N
(cid:3)
o f T k
(cid:0)
( k )
+
( k )
h e o r e
h a t t h
k o d 3
P r u n e d
1 0
( 2 n a g e n =
3
(cid:3) t r e e T ( a ) is k
k + 1
m o d 3 .
(cid:3)
( a ) d e n o t e k
( a ) , a n d s e t
(cid:3)
: = m in f N ( a k
(cid:3)
: = m a x f N ( a k
m 3 . 1 o f [ L a g
e e x p e c t e d s iz
+ 1 w it h a 6(cid:17) 0
E [ N
3 x + 1 t r e e s . T h e n o d e s t h a t
(cid:0) 1 ) (cid:17) 0 m o d 3 in t h e c o r r e s p o
c o m p le t e ly d e t e r m in e d b y t h
t h e n u m b e r o f le a v e s a t d e p t
k + 1
) : a m o d 3 ; a 6(cid:17) 0 m o d 3 g
k + 1
) : a m o d 3 ; a 6(cid:17) 0 m o d 3 g
a r ia s a n d W e is s 1 9 9 2 ] s h o w e
(cid:3)
e o f N ( a ) a v e r a g e d o v e r a ll k
m o d 3 is
(cid:0) (cid:1) k (cid:3) 4 ( a ) ] = : k 3
h
n d
e
h
;
:
d
a
a v
in
e
g
la b
u n
e ls
p r u n
n
e d
(cid:17)
t r
5
e e
m
.
o d 9 a r e c ir c le d ; s u c h n o d e s h a v e a
(2.1)
t h
I
e
n
f
[ A p
o llo w
p le
in
g
g
a t e
c o n
a
j
n
e
d
c t
L
u r
a
e
g
:
a r ia s 1 9 9 5 a ] w e p r o p o s e d
Conjecture C.
(
T
t
w
D
k
g
t
s
4 k ( 1 +
)
3
o t e s
h e n o
h ic h
+
( k )
(cid:20) 3
a r ia s
u r e C
t r o n g
B o
o ( 1 ) )
a s k !
t s u c h a c o
r m a liz e d d
+
D
(cid:0)
D
m u s t n e c e
b y ( 2 . 1 ) .
0 u s in g t h
1 9 9 5 a , x 2
, a n d a ls o
e r c o n j e c t u
+
t h N
1 .
n j e c t u
e n s it ie
( k ) : =
( k ) : =
s s a r ily
T a b le
e d a t a
] . T h
a p p e a
r e .
( k ) a n
r e it is
s
(cid:0) (cid:1) (cid:0) k 4
N
3
(cid:0) (cid:1) (cid:0) k 4
N
3
s a t is f y
1 g iv e
f r o m
e s e d a
r t o s u
(cid:0)
d N ( k )
n a t u r a l
+
( k ) ;
(cid:0)
( k ) ;
(cid:0) 0 < D
s e m p ir ic
[ A p p le g a
t a s u p p o
p p o r t t h
b
t o
( k
a l
t e
r t
e
e h a v e a s
e x a m in e
) (cid:20) 1 (cid:20)
d a t a f o r
a n d L a -
C o n j e c -
f o llo w in g
1
1
1
1
1
1
1
1
1
1
2
2
2
2
2
2
2
2
2
2
3
k
1
2
3
4
5
6
7
8
9
0
1
2
3
4
5
6
7
8
9
0
1
2
3
4
5
6
7
8
9
0
1
3
1
2
4
8
6
0
1
3
6
2
3
4
4
1
8
1
2
4
9
7
3
4
2
3
4
7
6
7
1
2
3
7
3
6
9
3
7
7
2
3
0
1
1
8
8
1
3
5
0
0
8
2
7
0
3
6
8
9
7
2
0
4
3
6
0
R
1
2
4
8
6
0
7
8
4
5
8
6
6
8
6
3
3
1
9
6
3
8
3
2
( k
4
8
1 4
2 4
4 2
7 6
3 8
5 4
7 0
7 6
3 8
7 0
6 6
5 0
3 6
5 0
0 6
7 0
1 2
2 4
9 0
6 0
7 2
9 0
2 8
5 2
6 6
7 2
2 4
2 0
) N
1
1
2
2
3
4
6
8
1 1
1 5
2 0
2 7
(cid:0)
1
1
1
2
2
3
4
5
6
9
1 1
1 6
2 0
2 7
3 6
4 8
6 4
8 7
1 4
5 4
0 6
7 4
6 3
8 4
4 9
6 8
5 9
4 9
5 2
4 7
( k )
1
1
2
3
4
5
7
9
N
1
1
1
2
3
4
5
7
9
3
7
3
0
1
5
3
7
+
2
3
4
6
8
1 0
1 4
1 8
2 4
3 2
4 2
5 5
7 4
0 0
3 4
7 8
3 7
1 1
1 3
4 8
3 6
8 8
1 4
4 4
0 9
8 4
3 0
0 0
3 6
8 8
( k )
1
1
2
3
4
5
1
1
2
3
4
5
7
9
3
7
3
1
1
5
(cid:0)
1
1
2
3
4
5
7
9
1 3
1 7
2 3
3 1
4 2
5 6
7 4
9 9
3 3
7 7
3 6
1 5
2 0
6 0
4 7
9 6
2 8
7 1
6 2
4 9
9 9
9 9
(cid:1) 4
3
:3
:7
:3
:1
:2
:6
:4
:9
:3
:7
:6
:5
:0
:1
:8
:7
:0
:3
:5
:3
:4
:6
:4
:6
:8
:7
:3
:8
:7
:6
k
3
8
7
6
1
2
9
9
2
6
8
7
9
2
3
7
3
8
0
4
5
0
7
2
3
7
6
1
5
7
D
0
0
0
0
0
0
0
0
0
0
0
0
0
0
0
0
0
0
0
0
0
0
0
0
0
0
0
0
0
0
(cid:0)
:7
:5
:4
:6
:4
:5
:5
:5
:4
:5
:4
:5
:4
:4
:4
:4
:4
:4
:4
:4
:4
:4
:4
:4
:4
:4
:4
:4
:4
:4
(
5
6
2
3
7
3
3
0
5
0
6
0
7
8
8
8
8
9
8
8
9
8
8
8
8
9
9
9
8
9
k
0
2
2
3
5
4
4
1
1
7
5
7
5
1
1
1
1
0
2
8
0
9
6
6
8
0
1
2
9
1
) D
1
1
1
1
1
1
1
1
1
1
1
1
1
1
1
1
1
1
1
1
1
1
1
1
1
1
1
1
1
1
+
:5
:6
:6
:8
:8
:7
:8
:8
:8
:8
:7
:7
:7
:7
:7
:7
:7
:7
:7
:7
:7
:7
:7
:7
:7
:7
:7
:7
:7
:7
(
0
8
8
9
9
8
6
0
0
0
7
4
5
8
9
8
8
5
4
3
5
6
5
5
3
4
4
4
4
4
k
0
8
8
8
8
0
9
2
2
2
4
2
8
2
1
4
2
3
6
8
1
2
8
0
8
1
8
6
7
8
)
TABLE 1.
t r e e s o f d e
N
p t
o
h
r m
k
a
.
liz e d e x t r e m e v a lu e s f o r 3 x + 1

198 ExperimentalMathematics,Vol.4(1995),No.3
| ConjectureC | .   |     |     |     |     |     |     |     |     |     |     |     |     |
| ----------- | --- | --- | --- | --- | --- | --- | --- | --- | --- | --- | --- | --- | --- |
|             | #   |     |     |     | +   |     |     |     |     |     |     |     |     |
T h e r e a r e p o s i t i v e c o n s t a n t s C a n d T h e m u lt it y p e G a lt o n { W a t s o n b r a n c h in g p r o -
(cid:0)
C s u c h t h a t c e s s B [ 9 ] h a s in d iv id u a ls o f s ix t y p e s , o n e f o r e a c h
|         |                          |                     |               |     |     |     | c o n g r u | e n c e c | la s s e s | m o d             | 9 t h a | t is n o n z e      | r o m o d 3 .     |
| ------- | ------------------------ | ------------------- | ------------- | --- | --- | --- | ----------- | --------- | ---------- | ----------------- | ------- | ------------------- | ----------------- |
|         | C (cid:0) (cid:20)       | D (cid:0) ( k ) < 1 | < D + ( k ) < | C + |     |     |             |           |            |                   |         |                     |                   |
|         |                          |                     |               |     |     |     | T h e y e   | v o lv e  | a s p ic   | t u r e d         | in F    | ig u r e 3 . I      | n d iv id u a ls  |
|         |                          |                     |               |     |     |     | la b e le d | 1 , 4 ,   | 5 a n d    | 7 e v o           | lv e d  | e t e r m in is t i | c a lly , h a v - |
| f o r a | l l s u (cid:14) c i e n | t ly la r g e k .   |               |     |     |     |             |           |            |                   |         |                     |                   |
|         |                          |                     |               |     |     |     | in g o n e  | c h ild   | o f s p    | e c i(cid:12) e d | t y p e | , w h ile in d      | iv id u a ls o f  |
I t e v e n s e e m s c o n c e iv a b le t h a t D (cid:0) ( k ) a n d D + ( k ) t y p e 2 o r 8 a lw a y s h a v e t w o c h ild r e n , o n e o f s p e c i-
h a v e lim it in g v a lu e s a s k ! 1 . I n S e c t io n 6 w e (cid:12) e d t y p e , w h ile t h e o t h e r ' s t y p e c a n b e o n e o f t h r e e ,
|         |                   |                    |                 |           |         |     | w it h e q | u a l p | r o b a b | ilit y . | F ig u r  | e 3 a ls o h a | s e d g e la - |
| ------- | ----------------- | ------------------ | --------------- | --------- | ------- | --- | ---------- | ------- | --------- | -------- | --------- | -------------- | -------------- |
| g i v e | f u r t h e r e v | id e n c e t h a t | s e e m s t o s | u p p o r | t C o n | -   |            |         |           |          |           |                |                |
|         |                   |                    |                 |           |         |     |            |         |           |          | (cid:0) 1 |                | 1              |
j e c t u r e C # a n d t h e e x is t e n c e o f lim it in g d e n s it ie s b e ls r e (cid:13) e c t in g w h e t h e r T ( n ) is 2 n o r ( 2 n (cid:0) 1 ) ,
3
|     |     |     |     |     |     |     |     |     |     | (cid:0) 1 |     |     |     |
| --- | --- | --- | --- | --- | --- | --- | --- | --- | --- | --------- | --- | --- | --- |
a s k ! 1 . t h a t is , w h e t h e r T ( n ) is e v e n o r o d d . T h e e d g e
|     |     |     |     |     |     |     | la b e ls | a r e c o | m p le t | e ly d e | t e r m | in e d b y t h | e t y p e s o f |
| --- | --- | --- | --- | --- | --- | --- | --------- | --------- | -------- | -------- | ------- | -------------- | --------------- |
3. BRANCHINGPROCESSMODELSFOR3x 1TREES t h e in d iv id u a ls a t t h e t w o e n d s o f t h e e d g e , h e n c e
+
|       |                  |                    |               |           |         |     | a r e d e t | e r m in  | e d b y | t h e G    | a lt o n | { W a t s o n p  | r o c e s s .    |
| ----- | ---------------- | ------------------ | ------------- | --------- | ------- | --- | ----------- | --------- | ------- | ---------- | -------- | ---------------- | ---------------- |
| W e c | o n s id e r t h | e q u e s t io n : | T o w h a t e | x t e n t | d o t h | e   |             |           |         |            |          |                  |                  |
|       |                  |                    |               |           |         |     | T h e       | m o d e l | B [ 9 ] | p e r m it | s a n    | u n a m b ig u o | u s a s s ig n - |
j
b r a n c h in g p r o c e s s m o d e ls B [ 3 ] f o r j (cid:21) 2 p r e s e n t e d m e n t o f n o d e la b e ls t o a ll n o d e s o f a b r a n c h in g p r o -
in [ L a g a r ia s a n d W e is s 1 9 9 2 ] a c c u r a t e ly im it a t e t h e c e s s t r e e , p r o v id e d t h a t a r o o t n o d e la b e l is g iv e n .
0
b e h a v io r o f 3 x + 1 t r e e s ? T h e s e m o d e ls a r e m u lt i- I f n is a n o d e la b e l a t le v e l l a n d n is a n o d e it is
2
t y p e G a lt o n { W a t s o n p r o c e s s e s [ A t h r e iy a a n d N e y c o n n e c t e d t o a t le v e l l + 1 , w e a s s ig n n 0 = 2 n o r n
3
0
1 9 7 2 ; H a r r is 1 9 6 3 ] . R e c a ll t h a t s u c h a p r o c e s s d e - a c c o r d in g t o w h e t h e r t h e e d g e c o n n e c t in g n t o n
s c r ib e s t h e e v o lu t io n o f a p o p u la t io n o f in d iv id u a ls is la b e le d e v e n o r o d d . T h e G a lt o n { W a t s o n p r o -
o f s e v e r a l t y p e s o v e r g e n e r a t io n s , w h e r e e a c h in d i- c e s s w it h t h e n o d e la b e ls a d d e d a n d in t e r p r e t e d a s
v id u a l liv e s o n e g e n e r a t io n . E a c h in d iv id u a l in d e - lo c a t io n s o f t h e in d iv id u a ls o n t h e lin e R b e c o m e s
p e n d e n t ly g iv e s r is e t o p r o g e n y in t h e n e x t g e n e r a - a b r a n c h i n g r a n d o m w a lk ; t h is is t h e t e r m u s e d f o r
t i o n o f s e v e r a l t y p e s a c c o r d in g t o a s p e c i(cid:12) e d p r o b - t h e s e m o d e ls in [ L a g a r ia s a n d W e is s 1 9 9 2 ] . T h e
a b ilit y d is t r ib u t io n . T h e b r a n c h in g p r o c e s s t r e e n o d e la b e ls a r e n e e d e d in t h a t r e f e r e n c e in o r d e r
d e s c r ib e s t h e d e s c e n d e n t s o f a s in g le in d iv id u a l a t t h a t t h e b r a n c h in g p r o c e s s c a n b e v ie w e d a s im i-
| g e n e r | a t io n 0 , a | n d le v e l l o f | t h e t r e e in c lu | d e s a | ll in d | i-  |            |           |         |         |        |                     |                |
| --------- | -------------- | ------------------ | --------------------- | ------- | ------- | --- | ---------- | --------- | ------- | ------- | ------ | ------------------- | -------------- |
|           |                |                    |                       |         |         |     | t a t in g | t h e g r | o w t h | o f 3 x | + 1 it | e r a t e s , b u t | t h e y p la y |
v id u a ls in g e n e r a t io n l . E d g e s c o n n e c t in d iv id u a ls n o r o le in t h is p a p e r .
t o t h e ir p r o g e n y in t h e n e x t g e n e r a t io n . S u c h a N o w le t X k b e a r a n d o m v a r ia b le e q u a l t o t h e
p r o c e s s is c o m p le t e ly d e s c r ib e d b y t h e p r o b a b ilit y n u m b e r o f le a v e s a t d e p t h k o f a s a m p le t r e e d r a w n
d is t r ib u t io n o f in d iv id u a ls o f e a c h t y p e . f r o m t h e b r a n c h in g p r o c e s s B [ 9 ] , s t a r t in g f r o m a
|     |     |     |     |     |             | 1         |           |     |     |             | 1         |           |     |
| --- | --- | --- | --- | --- | ----------- | --------- | --------- | --- | --- | ----------- | --------- | --------- | --- |
|     |     |     |     |     | ( p         | r o b .   | e a c h ) |     |     | ( p         | r o b .   | e a c h ) |     |
|     |     |     |     |     |             | 3         |           |     |     |             | 3         |           |     |
|     |     | 2   | 8 5 | 4   |             | 1 , 4 o   | r 7       | 1   | 7   |             | 2 , 5     | o r 8     |     |
|     |     | s   | s s | s   |             | s         |           | s   | s   |             | s         |           |     |
|     |     |     |     | A   |             | (cid:1)   |           |     | AA  |             | (cid:1)   |           |     |
|     |     |     |     |     | A           | (cid:1)   |           |     |     | AA          | (cid:1)   |           |     |
|     |     | 0 0 | 0   | 0   | A           | (cid:1) 1 | 0         |     | 0   | AA          | (cid:1) 1 |           |     |
|     |     |     |     |     | A           | (cid:1)   |           |     |     | AA          | (cid:1)   |           |     |
|     |     |     |     |     | A           | (cid:1)   |           |     |     | AA          | (cid:1)   |           |     |
|     |     | s   | s s |     | A (cid:1) s |           |           | s   |     | AA (cid:1)s |           |           |     |
|     |     | 1   | 4 7 |     | 2           |           |           | 5   |     | 8           |           |           |     |
FIGURE3.
T r a n s it io n s o f t h e b r a n c h in g p r o c e s s B [9 ]. T h e p a r e n t ( b o t t o m ) a lw a y s y ie ld s a c h ild b y t h e m a p
1
n 7! 2 n ( e d g e la b e l 0 ) , a n d it y ie ld s a c h ild b y t h e m u lt iv a lu e d m a p n 7! ( 2 n (cid:0) 1 ) ( e d g e la b e l 1 ) if n = 2 o r 8
3
m o d 9 .

|     |     |     |     |     |     |     | ApplegateandLagarias:TheDistributionof3x |     |     |     |     |     | 1Trees | 199 |
| --- | --- | --- | --- | --- | --- | --- | ---------------------------------------- | --- | --- | --- | --- | --- | ------ | --- |
+
|     |     |     |     |     |     |     |     |     |     |     | (cid:0) | (cid:1) k |     |     |
| --- | --- | --- | --- | --- | --- | --- | --- | --- | --- | --- | ------- | --------- | --- | --- |
s in g le in d iv id u a l o f t y p e d r a w n u n if o r m ly f r o m t h e ~ (cid:0) ~ + 4 ~D (cid:0) ~D +
|           |                         |              |         |            |           |                   | k   | E [N | ( k ) ] E | [N (   | k ) ] | 3    | ( k )    | ( k )    |
| --------- | ----------------------- | ------------ | ------- | ---------- | --------- | ----------------- | --- | ---- | --------- | ------ | ----- | ---- | -------- | -------- |
| s e t f 1 | ; 2 ; 4 ; 5 ; 7 ; 8 g   | . W e        | a r e g | o in g t   | o c o n   | s id e r e x -    |     |      |           |        |       |      |          |          |
|           |                         |              |         |            | 4         |                   | 1   | 1 :0 | 0         | 2 :0 0 | 1     | :3 3 | 0 :7 5 0 | 1 :5 0 0 |
| t r e m e | v a lu e s t a t is     | t ic s f o r | t h e q | u a n t it | y ( )     | (cid:0) k X f o r |     |      |           |        |       |      |          |          |
|           |                         |              |         |            | 3         | k                 | 2   | 1 :0 | 0         | 2 :7 7 | 1     | :7 8 | 0 :5 6 2 | 1 :5 5 7 |
| a s p e c | i(cid:12) e d n u m b e | r o f r e p  | e a t e | d in d e   | p e n d e | n t d r a w s     |     |      |           |        |       |      |          |          |
|           |                         |              |         |            |           |                   | 3   | 1 :0 | 0         | 3 :9 6 | 2     | :3 7 | 0 :4 2 2 | 1 :6 6 9 |
o f s u c h t r e e s a t d e p t h k . 4 2 :0 0 5 :4 6 3 :1 6 0 :6 3 3 1 :7 2 8
H o w m a n y in d e p e n d e n t d r a w s s h o u ld o n e a llo w 5 2 :0 0 7 :5 5 4 :2 1 0 :4 7 5 1 :7 9 2
in s u c h a \ r e p e a t e d b r a n c h in g p r o c e s s " m o d e l? A 6 3 :0 0 9 :9 9 5 :6 2 0 :5 3 4 1 :7 7 8
|                          |                  |           | k         |           |          |               | 7   | 3 :0 | 7   | 1 4 :3 1 | 7   | :4 9 | 0 :4 0 9 | 1 :9 1 1 |
| ------------------------ | ---------------- | --------- | --------- | --------- | -------- | ------------- | --- | ---- | --- | -------- | --- | ---- | -------- | -------- |
| n a (cid:127)(cid:16)v e | m o d e l is t o | t a k e 2 | (cid:1) 3 | d r a w s | , w h ic | h c o r r e - |     |      |     |          |     |      |          |          |
s p o n d s t o a llo w in g a ll r e s id u e c la s s e s a m o d 3 k + 1 8 4 :0 0 1 9 :2 0 9 :9 9 0 :4 0 1 1 :9 2 3
|           |                   |           |          |            |             |               | 9   | 5 :0 | 0   | 2 6 :4 5 | 1 3 | :3 2 | 0 :3 7 5 | 1 :9 8 6 |
| --------- | ----------------- | --------- | -------- | ---------- | ----------- | ------------- | --- | ---- | --- | -------- | --- | ---- | -------- | -------- |
| w it h a  | 6(cid:17) 0 m o d | 3 . A n   | a lt e r | n a t iv e | is t o      | t a k e in -  |     |      |     |          |     |      |          |          |
|           |                   |           |          |            |             |               | 1 0 | 7 :0 | 0   | 3 5 :9 7 | 1 7 | :7 6 | 0 :3 9 4 | 2 :0 2 6 |
| s t e a d | t h e s m a lle r | n u m b e | r R ( k  | ) o f p    | o s s ib le | d is t in c t |     |      |     |          |     |      |          |          |
|           |                   |           |          |            |             |               | 1 1 | 8 :3 | 2   | 4 8 :6 3 | 2 3 | :6 8 | 0 :3 5 2 | 2 :0 5 4 |
(cid:3)
3 x + 1 t r e e s t r u c t u r e s T ( a ) o f d e p t h k . T h e q u a n - 1 2 1 0 :8 1 6 5 :5 3 3 1 :5 7 0 :3 4 2 2 :0 7 6
| t it ie s R | ( k ) s t ill g r | o w e x p | o n e n t | ia lly in | k , a | n d b a s e d |     |        |     |          |     |      |          |          |
| ----------- | ----------------- | --------- | --------- | --------- | ----- | ------------- | --- | ------ | --- | -------- | --- | ---- | -------- | -------- |
|             |                   |           |           |           |       |               | 1 3 | 1 2 :9 | 2   | 8 9 :1 7 | 4 2 | :0 9 | 0 :3 0 7 | 2 :1 1 8 |
o n t h e d a t a f o r k (cid:20) 3 0 , A p p le g a t e a n d L a g a r ia s 1 4 1 7 :1 2 1 1 9 :5 8 5 6 :1 2 0 :3 0 5 2 :1 3 1
|             |                  |               |          |         |     |     | 1 5 | 2 2 :4 | 9 1 | 6 2 :1 2 | 7 4 | :8 3 | 0 :3 0 0 | 2 :1 6 6 |
| ----------- | ---------------- | ------------- | -------- | ------- | --- | --- | --- | ------ | --- | -------- | --- | ---- | -------- | -------- |
| [ 1 9 9 3 ] | e s t im a t e d | ( e m p ir ic | a l ly ) | t h a t |     |     |     |        |     |          |     |      |          |          |
|             |                  |               |          |         |     |     | 1 6 | 3 0 :1 | 6 2 | 1 8 :5 2 | 9 9 | :7 7 | 0 :3 0 2 | 2 :1 9 0 |
|             |                  |               | 1        | = k     |     |     |     |        |     |          |     |      |          |          |
1 : 8 7 < lim in f R ( k ) < 1 : 9 2 : 1 7 3 8 :4 2 2 9 4 :1 1 1 3 3 :0 3 0 :2 8 9 2 :2 1 1
k ! 1
|     |     |     |     |     |     |     | 1 8 | 4 9 :9 | 1 3 | 9 5 :9 4 | 1 7 7 | :3 8 | 0 :2 8 1 | 2 :2 3 2 |
| --- | --- | --- | --- | --- | --- | --- | --- | ------ | --- | -------- | ----- | ---- | -------- | -------- |
H o w d o t h e d a t a in T a b le 1 c o m p a r e w it h t h e 1 9 6 4 :4 9 5 3 3 :2 1 2 3 6 :5 0 0 :2 7 3 2 :2 5 5
p r e d ic t io n s f r o m t h e b r a n c h in g p r o c e s s m o d e l B [ 9 ] ? 2 0 8 5 :4 1 7 1 5 :9 6 3 1 5 :3 4 0 :2 7 1 2 :2 7 0
T o o b t a in a s e x a c t a n u m e r ic a l c o m p a r is o n w it h 2 1 1 1 2 :4 5 9 6 3 :6 2 4 2 0 :4 5 0 :2 6 8 2 :2 9 2
|              |                  |            |       |             |       |                      | 2 2 | 1 4 8 :3 | 8 1 2 | 9 4 :7 4 | 5 6 0 | :6 0 | 0 :2 6 5 | 2 :3 1 0 |
| ------------ | ---------------- | ---------- | ----- | ----------- | ----- | -------------------- | --- | -------- | ----- | -------- | ----- | ---- | -------- | -------- |
| T a b le     | 1 a s p o s s ib | le , w e c | o m p | u t e d , f | o r k | (cid:20) 3 0 , t h e |     |          |       |          |       |      |          |          |
|              |                  |            |       |             |       |                      | 2 3 | 1 9 3 :7 | 7 1 7 | 3 9 :0 1 | 7 4 7 | :4 7 | 0 :2 5 9 | 2 :3 2 7 |
| q u a n t it | ie s             |            |       |             |       |                      |     |          |       |          |       |      |          |          |
|              |                  |            |       |             |       |                      | 2 4 | 2 5 4 :3 | 8 2 3 | 3 5 :6 4 | 9 9 6 | :6 2 | 0 :2 5 5 | 2 :3 4 4 |
E [ N ~ (cid:0) ( k ) ] : = E [ m in f X : t a k e R ( k ) i. i. d . d r a w s g ] ; 2 5 3 3 4 :1 8 3 1 3 5 :9 6 1 3 2 8 :8 3 0 :2 5 2 2 :3 6 0
k
| +            |                    |             |           |               |           |                 | 2 6   | 4 4 1 :2 | 5 4 2   | 0 7 :6 2 | 1 7 7 1 | :7 7 | 0 :2 4 9 | 2 :3 7 5 |
| ------------ | ------------------ | ----------- | --------- | ------------- | --------- | --------------- | ----- | -------- | ------- | -------- | ------- | ---- | -------- | -------- |
| E [ N ~      | ( k ) ] : = E [ m  | a x f X k   | : t a k e | R ( k )       | i. i. d . | d r a w s g ] ; |       |          |         |          |         |      |          |          |
|              |                    |             |           |               |           |                 | 2 7   | 5 8 1 :6 | 3 5 6   | 4 7 :1 1 | 2 3 6 2 | :3 6 | 0 :2 4 6 | 2 :3 9 0 |
|              |                    |             |           |               |           |                 | 2 8   | 7 6 6 :9 | 4 7 5   | 7 5 :1 0 | 3 1 4 9 | :8 1 | 0 :2 4 3 | 2 :4 0 5 |
| u s in g     | t h e v a lu e s   | o f R ( k   | ) f r o   | m T a b       | le 1 ,    | d r a w in g    |       |          |         |          |         |      |          |          |
|              |                    |             |           |               |           |                 | 2 9 1 | 0 0 9 :7 | 4 1 0 1 | 5 9 :4 0 | 4 1 9 9 | :7 5 | 0 :2 4 0 | 2 :4 1 9 |
| t h e r o    | o t n o d e u n if | o r m ly    | f r o m   | f 1 ; 2 ;     | 4 ; 5 ; 7 | ; 8 g . T h e   |       |          |         |          |         |      |          |          |
|              |                    |             |           |               |           |                 | 3 0 1 | 3 3 1 :4 | 0 1 3 6 | 2 3 :4 3 | 5 5 9 9 | :6 7 | 0 :2 3 8 | 2 :4 3 3 |
| r e s u lt s | a p p e a r in     | T a b le 2  | .         |               |           |                 |       |          |         |          |         |      |          |          |
|              |                    |             |           | 4             |           |                 | TABLE | 2.       |         |          |         |      |          |          |
| I n t        | h is t a b le , b  | o t h D ~ + | ( k ) =   | ( ) (cid:0) k | E [ N ~ + | ( k ) ] a n d   |       |          |         |          |         |      |          |          |
3 E x p e c t e d v a lu e s o f t h e b r a n c h in g p r o -
| (cid:0) | 4 (cid:0) k | (cid:0) |     |     |     |     |     |     |     |     | (cid:6) |     |     |     |
| ------- | ----------- | ------- | --- | --- | --- | --- | --- | --- | --- | --- | ------- | --- | --- | --- |
D ~ ( k ) = ( ) E [ N ~ ( k ) ] e x h ib it s o m e in it ia l (cid:13) u c - c e s s . T h e q u a n t it e s E [N ~ ( k ) ] a r e d e (cid:12) n e d in t h e
3
(cid:0) o p p o s it e c o lu m n , a n d c a lc u la t e d a s e x p la in e d in
| t u a t io | n s , a n d t h e | n D ~ ( k | ) a p | p e a r s | t o s t e | a d ily d e - |     |     |     |     |     |     |     |     |
| ---------- | ----------------- | --------- | ----- | --------- | --------- | ------------- | --- | --- | --- | --- | --- | --- | --- | --- |
~ + t h e s id e b a r o n t h e n e x t p a g e . T h e la s t t w o c o lu m n s
c r e a s e w it h k , w h ile D ( k ) a p p e a r s t o s t e a d ily (cid:6) 4 (cid:0) k (cid:6)
|     |     |     |     |     |     |     | a r e d | e (cid:12) n e d | b y D ~ | ( k ) = | ( ) | E [N ~ | ( k ) ]. |     |
| --- | --- | --- | --- | --- | --- | --- | ------- | ---------------- | ------- | ------- | --- | ------ | -------- | --- |
3
| in c r e a   | s e w it h k .     | T h is   | c o n t r | a s t s w | it h t h  | e a n a lo -    |               |           |         |            |            |         |           |                  |
| ------------ | ------------------ | -------- | --------- | --------- | --------- | --------------- | ------------- | --------- | ------- | ---------- | ---------- | ------- | --------- | ---------------- |
| g o u s q    | u a n t it ie s in | T a b le | 1 ,       | w h ic h  | a p p e   | a r t o b e     |               |           |         |            |            |         |           |                  |
|              |                    |          |           |           |           |                 | d is t r ib u | t io n s  | f o r a | g e n e    | r a l c la | s s o f | b r a n   | c h in g p r o - |
| r o u g h ly | c o n s t a n t .  | I f w e  | c o m p   | u t e d   | t h e s e | e x p e c t e d |               |           |         |            |            |         |           |                  |
|              |                    |          |           |           |           |                 | c e s s e s , | p r o v e | d in    | S e c t io | n 4 .      | W e     | p r o v e | t h a t t h e    |
|              | ~ (cid:0)          |          | ~ +       |           |           | k               |               |           |         |            |            |         |           |                  |
v a lu e s E [ N ( k ) ] a n d E [ N ( k ) ] u s in g 2 (cid:1) 3 d r a w s #
|     |     |     |     |     |     |     | a n a lo g u | e o f | C o n j e | c t u r e | C d | o e s n ' t | h o ld | , a n d t h a t |
| --- | --- | --- | --- | --- | --- | --- | ------------ | ----- | --------- | --------- | --- | ----------- | ------ | --------------- |
in s t e a d o f R ( k ) d r a w s , t h e d is a g r e e m e n t w it h T a - (cid:0) +
|          |                |             |         |     |     |     | ~D ( k ) | ! 0 a | n d D ~ | ( k ) | ! 1 | a s k ! | 1 . |     |
| -------- | -------------- | ----------- | ------- | --- | --- | --- | -------- | ----- | ------- | ----- | --- | ------- | --- | --- |
| b le 1 w | o u ld b e e v | e n g r e a | t e r . |     |     |     |          |       |         |       |     |         |     |     |
I n S e c t io n 5 w e p r o v e t h e o r e t ic a l r e s u lt s c o n c e r n - 4. TAILPROBABILITIESFORLEAFCOUNT
#
in g t h e a n a lo g u e s o f C o n j e c t u r e s C a n d C f o r t h e DISTRIBUTIONS
| b r a n c h | in g p r o c e s s | m o d e | l B [ 9 ] | . W e | p r o v e | t h a t t h e |     |     |     |     |     |     |     |     |
| ----------- | ------------------ | ------- | --------- | ----- | --------- | ------------- | --- | --- | --- | --- | --- | --- | --- | --- |
a n a lo g u e o f C o n j e c t u r e C h o ld s f o r t h e s e s t a t is t ic s , W e c o n s id e r m u lt it y p e G a lt o n { W a t s o n p r o c e s s e s G
u s in g a r e s u lt o n t a il p r o b a b ilit ie s f o r le a f c o u n t h a v in g n t y p e s o f in d iv id u a ls . I n s u c h a p r o c e s s a n

200 ExperimentalMathematics,Vol.4(1995),No.3
in d iv id u a l o f t y p e i liv e s f o r e x a c t ly o n e t im e p e -
r i o d t a n d g iv e s r is e t o a s e t o f p r o g e n y o f v a r io u s
t y p e s a t t im e t + 1 . W e a s s u m e t h a t G h a s a (cid:12) -
n it e m e a n m a t r i x M = [ M ] , w h e r e M i;j 1 (cid:20) i;j (cid:20) n i;j
g i v e s t h e e x p e c t e d n u m b e r o f p r o g e n y o f t y p e j
p r o d u c e d b y a n in d iv id u a l o f t y p e i . W e a s s u m e
t h a t G is p o s i t i v e ly r e g u la r , w h ic h m e a n s t h a t s o m e
k
p o w e r M h a s a ll e n t r ie s s t r ic t ly p o s it iv e . U n d e r
t h e p o s it iv e r e g u la r it y a s s u m p t io n t h e m e a n m a t r ix
M h a s a m a x im a l r e a l e ig e n v a lu e (cid:26) o f m u lt ip lic it y
o n e , w h ic h w e c a ll t h e g r o w t h r a t e o f G . L e t N ( k ) i
d e n o t e t h e t o t a l n u m b e r o f in d iv id u a ls a t t im e k o f
a p r o c e s s s t a r t i n g f r o m a s in g le in d iv id u a l o f t y p e i
a t t im e 0 . W e s a y t h a t G h a s (cid:12) n i t e s e c o n d m o m e n t s
2
if E [ N ( 1 ) ] < 1 f o r 1 (cid:20) i (cid:20) n . i
W e p r o v e b e lo w a r e s u lt s h o w in g t h a t t h e u p p e r
a n d lo w e r t a ils o f t h e lo g a r it h m o f t h e le a f c o u n t
d is t r ib u t io n s N ( k ) o f m u lt it y p e G a lt o n { W a t s o n i
p r o c e s s e s h a v e d o u b le - e x p o n e n t ia l d e c a y in k a s
k ! 1 , p r o v id e d t h a t t h e p r o c e s s e s s a t is f y s o m e
m ild e x t r a c o n d it io n s , w h ic h w e n o w in t r o d u c e .
A m u lt it y p e G a lt o n { W a t s o n p r o c e s s is b o u n d e d ly
b
b
h
a
e
r a
e r
a v
n
a c
n c
o
e
in
h
h i n g
f p r o g
in o n
d iv id
t im e
if t h e r e is
e n y t h a t
e t i m e p e
u a l a lw a y
p e r io d .
a
a
r
s
n
n
io
h
u p
in d
d .
a s
p e r b o u
iv id u a l
I t is s t r
a t le a s
n d L o
( o f a n
i c t ly b
t t w o
n
y
r
p
t h e n u
t y p e ) c
a n c h i n g
r o g e n y
m -
a n
if
in
Theorem 4.1.
p
(cid:12)
v
r
n
a
o c
i t
lu
e
e
e
s s
m
(cid:26) ,
w i t h
e a n
a n d
L
n
m
i s
e t G b
t y p e s
a t r i x
s u p e r
e
t
M
c
h
r
a
a
i t
m
t
w
i c
u lt
i s p
i t h
a l (
i t
o
m
(cid:26)
y p e G
s i t i v e
a x i m
> 1 )
a
ly
a
.
lt o n
r e g
l r e
{
u
a
W
la
l
r
e
a t
,
i g
s
h
e
o
a
n
n
s
-
(i)
I
r
r
f
f
,
o
G
>
s
r
u
1
i s b o
(cid:26) p o s
c h t h
P r o b
(cid:20) i
u n
i t i
a t
f N
(cid:20)
d
v
n
e d ly b r a n
e c o n s t a n
k
( k ) > r i
a n d a l l
c
t
g
k
h
s
(cid:20)
(cid:21)
i n
(cid:11)
g
e
1
,
a
x
.
n
p
t h e
d
( (cid:0)
r e
(cid:14) ,
(cid:11)
e x i s
d e p e
( 1 +
t
n
(cid:14)
f o r
d i n
k
) )
g
a n
o
y
n
(ii)
I
m
s
f
f
t
o
o
a
r
G
m
n t
1
i s s t r i c t ly b r
e n t s , t h e r e e
s (cid:11) a n d (cid:14) , d
P r o b f N ( k ) i
(cid:20) i (cid:20) n a n d
a
x
e
<
n c h i
i s t f o
p e n d
k
r g
a l l k
n g
r
i n
(cid:20)
(cid:21)
a
g
a
n
e
1
n d h
y r <
o n r ,
x p ( (cid:0)
.
a s
(cid:26)
s u
(cid:11) (
(cid:12)
p
c
1
n
o
h
+
i t e
s i t
t h
(cid:14)
i
a
)
s e
v e
t
k
)
c o
c o
n
n
d
-
REMARKSONTABLE2
A
a
i
b
d
T
d
r
lt h o u g h a
t d e p t h k ,
m o d 9 , b
r a n c h in g p
is t r ib u t io n
h e c u m u la
is t r ib u t io n
e s p e c t iv e ly
b r a n c h in g p r o c e s s o f t h e t y p e w e a r e c o n s id e r in g h a s a d o u b le - e x p o n e n
(cid:6) ~ t h e E [N ( k ) ] e n t r ie s in T a b le 2 w e r e c o m p u t e d in s in g le - e x p o n e n t ia l
e a r a n d o m v a r ia b le c o u n t in g t h e n u m b e r o f le a v e s a t d e p t h k o f a
i
r o c e s s B [9 ], s t a r t in g f r o m a s in g le in d iv id u a l o f t y p e i . L e t P [X = x ] k
i
a n d X w e r e c o m p u t e d f r o m t h e r e c u r s io n s o f X k k
i
= 1 ] = 1 ; P [X 0
i 2 i
= x ] = P [X = x ] if i = 1 ; 4 ; 5 ; 7 ; P [X k k (cid:0) 1
(cid:18) 1 4 1 X = y ] + P P [X = y ] + P [X k (cid:0) 1 k (cid:0) 1 2 2 i
= x ] = P [X = x (cid:0) y ] P [X k k (cid:0) 1
3
y = 0
(cid:18) 1 2 5 X P [X = y ] + P [X = y ] + P k (cid:0) 1 k (cid:0) 1 8 2 i
= x ] = P [X = x (cid:0) y ] P [X k k (cid:0) 1
3
y = 0
X
i 1
P [X = x ] = = x ]: P [X k k 6
i m o d 9
t iv e d is t r ib u t io n f u n c t io n f ( t ) o f t h e n u m b e r o f le a v e s w a s t h e n c o m p k
s o f t h e m in im u m a n d m a x im u m o f R ( k ) d r a w s w e r e c o m p u t e d u s in g 1 (cid:0)
. T h e e n t ir e c o m p u t a t io n t o o k a b o u t 1 5 m in u t e s o n a 1 5 0 M H z M I P S
t ia l n u
t im e a
s a m p le
:= P r o
7 [X k (cid:0) 1
8 [X k (cid:0) 1
u t e d . F
( 1 (cid:0) f k
R 4 4 0 0
m b e r o f p o s
s f o llo w s : L
t r e e d r a w n
i
= x g . b f X k
(cid:19) = y ]
;
(cid:19) = y ]
;
in a lly t h e c
R ( k )
( t ) ) a n d
p r o c e s s o r .
s ib le t r e e s
i , f o r e t X k
f r o m t h e
T h e n t h e
u m u la t iv e
R ( k )
f ( t ) , k

ApplegateandLagarias:TheDistributionof3x
+
1Trees 201
B
s
q
p
p
G
o
(
f
s
b
w
e f o r e g iv in g t h e p r o o f , w e n o t e t h a t t h e
io n o f e it h e r p a r t o f t h e t h e o r e m c e r t a
u ir e s o m e e x t r a r e s t r ic t io n o n t h e G a lt o n {
r o c e s s G b e y o n d b e in g p o s it iv e ly r e g u la r
e r c r it ic a l. C o n c e r n in g ( i) , s u p p o s e a s in
a lt o n { W a t s o n p r o c e s s G h a s t h e p r o b a b
(cid:0) 4
f m o (cid:11) s p r in g s a t is f y in g p = c m f o r m
s o G h a s a (cid:12) n it e s e c o n d m o m e n t ) . T h e n
k k
P r o b f N ( k ) > r g (cid:21) P r o b f N ( 1 ) > r g (cid:21) 1 1
(cid:21)
o r s u (cid:14) c ie n t ly la r g e r , w h ic h v io la t e s t h e
io n in ( i) . C o n c e r n in g ( ii) , if G is n o t
r a n c h in g , a n d p > 0 , t h e n 1
k k
P r o b f N ( k ) < r g (cid:21) ( p ) ; 1 1
h ic h v io la t e s t h e c o n c lu s io n in ( ii) .
c o n c lu -
in ly r e -
W a t s o n
a n d s u -
g le - t y p e
ilit y p m
la r g e m
k p r
(cid:0) 4 k
c r ;
c o n c lu -
s t r ic t ly
Proof. (i)
s
b
o
d
w
t
a
A
v
o
a
s
t
w
S u p p o s e t h a t r > (cid:26) is g iv e n . B y h y p o t h e -
is t h e r e is a (cid:12) n it e b o u n d L f o r t h e m a x im u m n u m -
e r o f p r o g e n y t h a t a s in g le in d iv id u a l c a n h a v e in
n e t im e p e r io d . T h e a r g u m e n t w e g iv e d o e s n o t
e p e n d o n t h e t y p e o f t h e i n d iv id u a l a t t im e 0 , s o
e o m it e x p lic it r e f e r e n c e t o it .
( i)
L e t N ( k ) d e n o t e t h e n u m b e r o f in d iv id u a ls o f
y p e i a t t im e k , a n d d e (cid:12) n e t h e t y p e v e c t o r v ( k )
t p e r io d k b y
( 1 ) ( 2 ) ( n )
v ( k ) : = ( N ( k ) ; N ( k ) ; : : : ; N ( k ) ) :
( i;j ) ls o le t N ( k ; k + 1 ) d e n o t e t h e n u m b e r o f in d i-
id u a ls o f t y p e j a t p e r io d k + 1 t h a t a r e p r o g e n y
f a n in d iv id u a l o f t y p e i a t p e r io d k .
k
S u p p o s e t h a t N ( k ) > r . W e c la im t h a t t h e r e is
c o n s t a n t k d e p e n d in g o n r a n d a c o n s t a n t (cid:14) > 0 0
u c h t h a t , f o r a ll k (cid:21) k , t h e r e is s o m e in t e r m e d ia t e 0
im e l w it h 0 (cid:20) l (cid:20) k (cid:0) 1 a n d a p a ir ( i ; j ) o f t y p e s
it h M 6= 0 , s u c h t h a t i;j
( i) k
N ( l ) (cid:21) ( 1 + (cid:14) )
(4.1)
a n d
N
( i;j )
( l ; l + 1 ) (cid:21) ( 1 + (cid:14) ) M i;j N
( i)
( l ) :
(4.2)
W e a r g u e b y c o n t r a d ic t io n , a n d s u p p o s e t h e r e w e r e
n o s u c h t im e l . S e t e = ( 1 ; 1 ; : : : ; 1 ) a n d o b s e r v e
t h a t a ll t h e t y p e v e c t o r s s a t is f y c o o r d in a t e w is e t h e
in e q u a lit y
k
v ( l + 1 ) (cid:20) ( 1 + (cid:14) ) v ( l ) M + ( 1 + (cid:14) ) L e ;
b e c a u s e t h e (cid:12) r s t t e r m o n t h e r ig h t b o u n d s t h e c o n -
t r ib u t io n t o v ( l + 1 ) o f in d iv id u a ls o f t y p e j a t t im e
l + 1 t h a t a r e p r o g e n y o f t h o s e t y p e s i a t t im e l f o r
w h ic h ( 4 . 2 ) d o e s n ' t h o ld , w h ile t h e s e c o n d t e r m o n
t h e r ig h t b o u n d s t h e c o n t r ib u t io n f r o m t y p e s i f o r
w h ic h ( 4 . 1 ) d o e s n ' t h o ld . I t e r a t in g t h is in e q u a lit y
f o r 0 (cid:20) l (cid:20) k (cid:0) 1 s t a r t in g w it h v ( 0 ) (cid:20) e , w e h a v e
k v ( k ) (cid:20) L ( 1 + (cid:14) ) e
2 k 2 k
(cid:2) ( I + ( 1 + (cid:14) ) M + ( 1 + (cid:14) ) M + (cid:1) (cid:1) (cid:1) + ( 1 + (cid:14) ) M )
( w h e r e I is t h e id e n t it y ) . B y P e r r o n { F r o b e n iu s
t h e o r y t h e m a t r ix M h a s s p e c t r a l r a d iu s (cid:26) , a n d b y
t h e p o s it iv e r e g u la r it y h y p o t h e s is it s s e t o f e ig e n -
v a lu e s o n t h e c ir c le j z j = (cid:26) c o n s is t s o f a s in g le
s im p le e ig e n v a lu e a t z = (cid:26) . T h e r e f o r e t h e r e is a
c o n s t a n t c w it h 0
k k
e M (cid:20) c (cid:26) e : 0
T h u s t h e p r e c e d in g in e q u a lit y f o r v ( k ) y ie ld s
2 k k
v ( k ) (cid:20) c ( k + 1 ) L ( 1 + (cid:14) ) (cid:26) e ; 0
h e n c e
T 2 k k N ( k ) = v ( k ) e (cid:20) c n ( k + 1 ) L ( 1 + (cid:14) ) (cid:26) : 0
p
I f w e t h e r e f o r e c h o o s e (cid:14) s o t h a t 1 < 1 + (cid:14) < r = (cid:26) ,
k
t h is b o u n d c o n t r a d ic t s N ( k ) > r p r o v id e d t h a t
k (cid:21) k , p r o v in g t h e c la im . 0
k
T o b o u n d P r o b f N ( k ) > r g it t h u s s u (cid:14) c e s t o
b o u n d t h e p r o b a b ilit y o f t h e e v e n t ( 4 . 1 ) a n d ( 4 . 2 )
o c c u r r in g o v e r a ll t r ip le s ( i ; j ; l ) . N o w t h e r a n d o m
( i;j ) ( i)
v a r ia b le N ( l ; l + 1 ) is a s u m o f N ( l ) in d e -
p e n d e n t d r a w s f r o m a n in t e g e r - v a lu e d p r o b a b ilit y
d is t r ib u t io n f p g , w h e r e p is t h e p r o b a b i lit y t h a t m m
a n in d i v id u a l o f t y p e i o n G h a s e x a c t ly m p r o g e n y
o f t y p e j . B y d e (cid:12) n it io n t h e d is t r ib u t io n f p g h a s m
e x p e c t e d v a lu e E [ p ] = M , a n d w e a ls o k n o w i;j

202 ExperimentalMathematics,Vol.4(1995),No.3
t
p
W
t
P
h a
ly
e
h e
r o
t
C
is
b
b
p
h
s
o
f
m
e
1
u
N
=
r n o
9 9 2
n d
( i;j
(cid:11)
,
)
(
0
' s
p
l ;
f
t
.
l
o
h
2
+
r
e
3
o
4
1
a ll
r e m
] ) w
) (cid:21)
m
( a
it h
( 1
(cid:21)
s
+
(cid:20)
q
N
L .
u o t
( i)
(
(cid:14) ) E
e x p
N
e d
l )
[ p ]
( (cid:0)
o w w e c
in [ L a g a r
d r a w s t o
( i)
N ( l ) g
( i)
(cid:11) N ( l ) )
a
ia
o
;
n
s
b
a p -
a n d
t a in
(4.3)
w
W
t
a
o
v
n
h e r e (cid:11) = (cid:0) g ( ( 1 + (cid:14) ) E [ p ] ) w it h
L n o X
m (cid:18)
g ( a ) : = s u p p e (cid:18) a (cid:0) lo g m
(cid:18) 2 R
m = 0
e c h e c k t h a t (cid:11) > 0 . C e r t a in ly g ( a )
a k in g (cid:18) = 0 a b o v e , a n d t h e s t r ic t c o n v e x
L
X
m (cid:18)
lo g p e m
m = 0
l lo w s o n e t o c h e c k t h a t f o r a > E [ p ] t h e m
n t h e r ig h t s id e is n o t a t (cid:18) = 0 , h e n c e (cid:11)
N o w c o m b in in g ( 4 . 1 ) , ( 4 . 2 ) a n d ( 4 . 3 ) w
k 2
P r o b f N ( k ) > r g (cid:20) n k e x p ( (cid:0) (cid:11) ( 1 +
a li d f o r k (cid:21) k . D e c r e a s in g (cid:11) a n d (cid:14) t o w 0
e c e s s a r y , w e o b t a in t h e c o n c lu s io n o f p a
:
(cid:21) 0 , b
it y o f
in im iz e
> 0 .
e g e t
k
(cid:14) ) ) ;
a r d s 0 a
r t ( i) .
y
r
s
(ii)
t
t
v
o
l
o
t
t
t
P
S u p p o s e t h a t r < (cid:26) is g iv e n . T h e a s s u m p t io n
h a t t h e p r o c e s s is s t r ic t ly b r a n c h in g g u a r a n t e e s
t
h a t N ( t ) (cid:21) 2 f o r a ll t (cid:21) 1 a n d 1 (cid:20) i (cid:20) n . N o w i
ie w a t r e e o f d e p t h k a s c o n s is t in g o f a r o o t e d t r e e
f d e p t h t t h a t h a s N ( t ) s u b t r e e s , e a c h o f d e p t h
: = k (cid:0) t , g r o w i n g f r o m e a c h o f it s le a v e s . A ll
f t h e s e s u b t r e e s g r o w in d e p e n d e n t ly , a n d e a c h o f
k
h e m c a n h a v e a t m o s t r le a v e s , b e c a u s e t h e w h o le
k
r e e h a s r le a v e s b y h y p o t h e s is . U s in g t h e f a c t
t
h a t N ( t ) (cid:21) 2 f o r a ll t (cid:21) 1 , w e o b t a in t h e b o u n d i
k
r o b f N ( k ) < r g i
k N ( t) i
(cid:20) ( P r o b f d e p t h - l s u b t r e e h a s < r le a v e s g )
t k 2
(cid:20) ( m a x f P r o b f N ( l ) < r g g ) : j
1 (cid:20) j (cid:20) n
(4.4)
b
(
p
o
1
o
W
u
(cid:0)
s
e
n d
(cid:11)
it iv
c h o
t h
) k
e ly
o s e t
e p r o
h a s n
r e g u
b
o
la
=
a b
m
r
(cid:11) k
ilit y
o r e
a n d
f o
t
t h
s e
r
h
a
c
a
n
o
a
t
n
s
a
k
r
d
m a ll
t r e e
le a v
m o m
(cid:11)
o
e s .
e n
a
f
t
n d
d e
S in
s e
w is h
p t h l
c e M
x is t , t
t o
=
is
h e
K
T
s u
e s t
h e o
c h
e n {
r e m
t h a
E [ N
S t ig u m
1 ] a p
t
( l ) ] = i
t h e
p lie
( u i
o
s
+
r e m
t o
o (
g
1
[ K
iv
) )
e
e
(cid:26)
s
l
t
p
e n
o s
a
a
it
s
n
iv
l
d
e
!
S
c
t ig
o n
1
u
s
:
m
t a n
1
t
9
s
6 6
u
,
i
(4.5)
F u r t h e r m o r e , b y t h e (cid:12) n it e s e c o n d m o m e n t a s s u m p -
t io n , t h e r e is a (cid:12) n it e u p p e r b o u n d o n t h e s e c o n d
l m o m e n t o f N ( l ) = (cid:26) v a lid f o r a ll l (cid:21) 1 [ H a r r is 1 9 6 3 , i
T h e o r e m 9 . 2 ] . H e n c e b y C h e b y s h e v ' s in e q u a lit y
t h e r e is a c o n s t a n t (cid:13) < 1 s u c h t h a t
P r o b f N ( l ) < E [ N ( l ) ] g (cid:20) (cid:13) i i
f o r a ll l (cid:21) 1 a n d 1 (cid:20) i (cid:20) n . T o a p p ly t h is in ( 4 . 4 ) , it
k
s u (cid:14) c e s t o a r r a n g e t h a t E [ N ( l ) ] > r . N o w ( 4 . 5 ) i
(cid:3)
im p lie s t h a t t h e r e is a p o s it iv e c o n s t a n t c s u c h
t h a t f o r 1 (cid:20) i (cid:20) n ,
(cid:3) l
E [ N ( l ) ] (cid:21) c (cid:26) i
(cid:22)c
f o r a ll l (cid:21) 1 . W r it e r = (cid:26) w it h 0 < (cid:22)c < 1 a n d
c h o o s e
(cid:3)
l = (cid:22)c k (cid:0) lo g ( c ) ; 2
t h e p o in t b e in g t h a t w it h t h is c h o ic e w e h a v e
(cid:3) l k
E [ N ( l ) ] (cid:21) c (cid:26) (cid:21) r j
f o r 1 (cid:20) j (cid:20) n , t h e la s t in e q u a lit y d e p e n d in g o n t h e
f a c t t h a t (cid:26) (cid:21) 2 . T h u s , f o r 1 (cid:20) j (cid:20) n , w e g e t
k
P r o b f N ( l ) < r g ] (cid:20) P r o b f N ( l ) < E [ N ( l ) ] g (cid:20) (cid:13) j j j
(cid:3) f o r a ll l (cid:21) 1 . S e t t in g (cid:13) = e x p ( (cid:0) (cid:11) ) , w e g e t f r o m
( 4 . 4 ) t h a t
k (cid:3) k (cid:0) l
P r o b f N ( k ) < r g (cid:20) e x p ( (cid:0) (cid:11) 2 )
(cid:3) (cid:3) ( 1 (cid:0) i) k
= e x p ( (cid:0) (cid:11) c c )
k
(cid:20) e x p ( (cid:0) (cid:11) ( 1 + (cid:14) ) )
w it h (cid:11) > 0 a n d (cid:14) > 0 . (cid:3)
5. APPLICATION TO 3x
+
1 BRANCHING PROCESS
MODELS
W
m
k
t
,
h
e
o d
m
a t
c o n s
e l in
a k in
w e
id e r
w h
g S
a r e
n o w
ic h t h
( k ) in
in t e r
a \
e m
d e p
e s t e
r e p
o d
e n
d
e a
e l
d e
in
t e
B
n t
a
d
[ 9
t
r e
b r a n
] is g
r ia ls .
t h e
c
r
m
h
o
T
in
w
h
in
g
n
e
im
p r o
t o d
s t a t
u m
c e s s
e p t
is t ic
a n
"
h
s
d

|     |     |     |     |     |     |     |     |     | ApplegateandLagarias:TheDistributionof3x |     |     |     | 1Trees | 203 |
| --- | --- | --- | --- | --- | --- | --- | --- | --- | ---------------------------------------- | --- | --- | --- | ------ | --- |
+
m a x im u m o f t h e n u m b e r o f le a v e s o v e r t h e s e S ( k ) T h e k e y p o in t o f t h e p r o o f c o n c e r n s t h e s t r ic t
t r ia ls . W e a r e in t e r e s t e d in t h e c a s e t h a t S ( k ) b r a n c h in g p r o p e r t y . A lt h o u g h B [ 9 ] is n o t s t r ic t ly
g r o w s e x p o n e n t ia lly in k , s o w e c o n s id e r S ( k ) = b r a n c h in g , r e p e a t e d a p p lic a t io n o f it f o r f o u r t im e
k
b (cid:28) c , w h e r e (cid:28) > 1 is a (cid:12) x e d c o n s t a n t . T h e r e le v a n t p e r io d s is . T h is is e a s y t o c h e c k u s in g t h e b r a n c h -
r a n d o m v a r ia b le s a r e in g d a t a in F ig u r e 3 . T h e r e p e a t e d b r a n c h in g p r o -
4
(cid:0) k c e s s G = B [ 9 ] ( (cid:3) 4 ) h a s m e a n m a t r ix M , w h ic h h a s
| ~N  | ( k ) =          | m in f   | X : t   | a k e b (cid:28) | c i.i.d          | . d r a w | s f r o m | B [9 ]g ;   |             |         |              |                       |                    |                 |
| --- | ---------------- | -------- | ------- | ---------------- | ---------------- | --------- | --------- | ----------- | ----------- | ------- | ------------ | --------------------- | ------------------ | --------------- |
|     | (cid:28)         |          | k       |                  |                  |           |           |             |             |         | 4            |                       |                    |                 |
|     |                  |          |         |                  |                  |           |           |             | g r o w t h | r a t e | (cid:26) , a | n d it h a s (cid:12) | n it e s e c o n d | m o m e n t s   |
| ~N  | +                |          |         |                  | k                |           |           |             |             |         |              |                       |                    |                 |
|     | (cid:28) ( k ) = | m a x    | f X k : | t a k e b        | (cid:28) c i.i.d | . d r a   | w s f r o | m B [9 ]g : |             |         |              |                       |                    |                 |
|     |                  |          |         |                  |                  |           |           |             | s in c e it | is b o  | u n d e      | d ly b r a n c h      | in g . N o w p     | a r t ( ii) o f |
|     |                  |          |         |                  |                  | 4 k       | ~ (cid:0) | (cid:0) 1   | T h e o r e | m 4 . 1 | a p p lie    | s t o G , t o         | s h o w t h a t    |                 |
| T h | e s c a          | le d r a | n d o m | v a r ia         | b le s           | ( ) ( N   | ( k )     | ) a n d     |             |         |              |                       |                    |                 |
|     |                  |          |         |                  |                  | 3         | (cid:28)  |             |             |         |              |                       |                    |                 |
| 4   | (cid:0) k ~ +    |          |         |                  |                  | (cid:0)   | (cid:0) 1 | +           |             |         |              |                       |                    |                 |
( ) N (cid:28) ( k ) a r e a n a lo g o u s t o (D ( k ) ) a n d D ( k ) (cid:0) k k k
3 P r o b f N ~ ( 4 k ) < r g (cid:20) (cid:28) e x p ( (cid:0) (cid:11) ( 1 + (cid:14) ) )
(cid:28)
| in  | T a b le | 1 . |     |     |     |     |     |     |     |     |     |     |     |     |
| --- | -------- | --- | --- | --- | --- | --- | --- | --- | --- | --- | --- | --- | --- | --- |
W e (cid:12) r s t p r o v e t h a t a n a n a lo g u e o f C o n j e c t u r e C 4 4
|     |     |     |     |     |     |     |     |     | f o r a n y | r < | ( 3 ) . | A s in t h e | a r g u m e n t | a b o v e , w e |
| --- | --- | --- | --- | --- | --- | --- | --- | --- | ----------- | --- | ------- | ------------ | --------------- | --------------- |
h o ld s f o r t h is \ r e p e a t e d b r a n c h in g p r o c e s s " m o d e l c o n c lu d e t h a t , w it h p r o b a b ilit y o n e ,
| u s     | in g B [  | 9 ] .   |           |                |                |         |           |                  |     |     |       |                 | (cid:0) (cid:1) |     |
| ------- | --------- | ------- | --------- | -------------- | -------------- | ------- | --------- | ---------------- | --- | --- | ----- | --------------- | --------------- | --- |
|         |           |         |           |                |                |         |           |                  |     |     |       | (cid:0) 1       | = k 4 4         |     |
| Theorem |           | 5.1.    |           |                |                |         |           |                  |     | lim | in f  | ( N ~ ( 4 k ) ) | (cid:21) :      |     |
|         |           |         |           |                |                |         |           |                  |     |     | k ! 1 | (cid:28)        | 3               |     |
|         |           |         | F o r a   | n y (cid:12) x | e d (cid:28) > | 1 , w   | i t h p r | o b a b i li t y |     |     |       |                 |                 |     |
| o n     | e , t h e | b r a n | c h i n g | p r o c e      | s s B [ 9      | ] h a s |           |                  |     |     |       |                 |                 |     |
i
|     |     |     |     |     |     |     |     |     | S in c e N | ( k ) (cid:20) | N ( k | + i ) (cid:20) 2 N | ( k ) f o r 0 (cid:20) | i (cid:20) 3 , w e |
| --- | --- | --- | --- | --- | --- | --- | --- | --- | ---------- | -------------- | ----- | ------------------ | ---------------------- | ------------------ |
~ (cid:0) 1 = k ~ + 1 = k 4 c o n c lu d e t h a t , w it h p r o b a b ilit y o n e ,
|     | lim | ( N (cid:28) | ( k ) ) | =   | lim ( N | (cid:28) ( k ) ) | =   | 3 : |     |     |     |     |     |     |
| --- | --- | ------------ | ------- | --- | ------- | ---------------- | --- | --- | --- | --- | --- | --- | --- | --- |
|     | k ! | 1            |         | k   | ! 1     |                  |     |     |     |     |     |     |     |     |
Proof.
|     |     |     |     |     |     |     |     |     |     |     |     | ~ (cid:0) 1 = k | 4   |     |
| --- | --- | --- | --- | --- | --- | --- | --- | --- | --- | --- | --- | --------------- | --- | --- |
T h e p r o c e s s h a s m e a n m a t r ix lim in f ( N (cid:28) ( k ) ) (cid:21) (cid:26) = :
|     |     |     |         |     |     |     |     |     |     |     | k ! 1 |     | 3   |     |
| --- | --- | --- | ------- | --- | --- | --- | --- | --- | --- | --- | ----- | --- | --- | --- |
|     |     |     | T y p e |     |     |     |     |     |     |     |       |     |     |     |
@@ C o m b in in g t h is w it h ( 5 . 2 ) a n d u s in g t h e f a c t t h a t
|     |     |     | 1   | 4   | 7   | 2 5 | 8   |     |         |     |     |     |     |     |
| --- | --- | --- | --- | --- | --- | --- | --- | --- | ------- | --- | --- | --- | --- | --- |
|     |     |     |     |     |     |     |     |     | (cid:0) | +   |     |     |     |     |
T y p e @ N ~ ( k ) (cid:20) N ~ ( k ) in a n y s a m p lin g o f t r e e s , w e c o n -
|     |     |     |     |     |     |     |     |     | (cid:28)   | (cid:28)  |          |                       |                     |                     |
| --- | --- | --- | --- | --- | --- | --- | --- | --- | ---------- | --------- | -------- | --------------------- | ------------------- | ------------------- |
|     |     |     | 1 0 | 0   | 0   | 1 0 | 0   |     |            |           |          |                       |                     |                     |
|     |     |     |     |     |     |     |     |     | c lu d e t | h a t lim | ( N ~    | + ( k ) ) 1 = k a n d | lim ( N ~ (cid:0) ( | k ) ) 1 = k b o t h |
|     |     |     |     |     |     |     |     |     |            |           | (cid:28) |                       | (cid:28)            |                     |
|     |     |     |     |     |     |     |     |     |            | k !       | 1        |                       | k ! 1               |                     |
|     |     |     | 4 0 | 0   | 0   | 0 0 | 1   |     |            |           | 4        |                       |                     |                     |
|     |     |     |     |     |     |     |     |     | e x is t a | n d e q   | u a l    | w it h p r o b a      | b ilit y o n e .    | (cid:3)             |
3
|     |     |     |     |     |     |     |     | (5.1) | Remark. |     |     |     |     |     |
| --- | --- | --- | --- | --- | --- | --- | --- | ----- | ------- | --- | --- | --- | --- | --- |
|     |     |     | 7 0 | 0   | 0   | 0 1 | 0   |       |         |     |     |     |     |     |
M : = T h is p r o o f a p p lie s t o a ll t h e b r a n c h in g p r o -
|     |     |     | 1   | 4   | 1   |     |     |     |     |     | j   |     |     |     |
| --- | --- | --- | --- | --- | --- | --- | --- | --- | --- | --- | --- | --- | --- | --- |
2 0 0 0 c e s s m o d e ls B [ 3 ] w it h j (cid:21) 2 , b e c a u s e a ll t h e p r o -
|     |     |     | 3   | 3   | 3   |     |     |     |                  | j (     | (cid:3) 4 ) |                    |                   |                   |
| --- | --- | --- | --- | --- | --- | --- | --- | --- | ---------------- | ------- | ----------- | ------------------ | ----------------- | ----------------- |
|     |     |     |     |     |     |     |     |     | c e s s e s      | B [ 3 ] | h a         | v e t h e s t r ic | t b r a n c h in  | g p r o p e r t y |
|     |     |     | 5 1 | 0   | 0   | 0 0 | 0   |     |                  |         |             |                    |                   |                   |
|     |     |     |     |     |     |     |     |     | f o r j (cid:21) | 2 . I t | d o e s     | n o t a p p ly     | t o t h e b r a n | c h in g p r o -  |
|     |     |     |     |     |     | 1 1 | 1   |     |                  |         |             |                    |                   |                   |
8 0 0 1 c e s s e s B [ 1 ] a n d B [ 3 ] , b e c a u s e t h e y h a v e n o it e r a t e
|     |     |     |     |     |     | 3 3 | 3   |     |               |        |           |                     |                 |                 |
| --- | --- | --- | --- | --- | --- | --- | --- | --- | ------------- | ------ | --------- | ------------------- | --------------- | --------------- |
|     |     |     |     |     |     |     |     |     | p o s s e s s | in g t | h e s t r | ic t b r a n c h in | g p r o p e r t | y . I n f a c t |
|     |     |     |     |     |     |     |     |     | t h e lo w    | e r b  | o u n d   | ( 5 . 2 ) is f a ls | e f o r B [ 1   | ] a n d B [ 3 ] |
4
w it h le f t - e ig e n v e c t o r v = ( 1 ; 1 ; 1 ; 1 ; 1 ; 1 ) , a n d M 4
|     |            |        |          |         |          |          |         |                | w h e n e v | e r (cid:28) > | 3 . |     |     |     |
| --- | ---------- | ------ | -------- | ------- | -------- | -------- | ------- | -------------- | ----------- | -------------- | --- | --- | --- | --- |
| h a | s p o s it | iv e e | n t r ie | s s o B | [ 9 ] is | p o s it | iv e ly | r e g u la r : |             |                |     |     |     |     |
#
|     |           |           |           |          |          |             |           |               | W e n o w   | s h o w   | t h a   | t t h e a n a lo    | g u e o f C o n  | j e c t u r e C   |
| --- | --------- | --------- | --------- | -------- | -------- | ----------- | --------- | ------------- | ----------- | --------- | ------- | ------------------- | ---------------- | ----------------- |
| c o | m p a r e | [ L a g   | a r ia s  | a n d W  | e is s   | 1 9 9 2 ,   | T h e o r | e m 3 . 2 ] . |             |           |         |                     |                  |                   |
|     |           |           |           |          |          |             |           |               | is f a ls e | f o r t h | e \ r e | p e a t e d b r a n | c h in g p r o c | e s s " m o d e l |
| I t | is c e r  | t a in ly | b o u n   | d e d ly | b r a n  | c h i n g , | s o p a   | r t ( i) o f  |             |           |         |                     |                  |                   |
|     |           |           |           |          |          |             | 4         |               | u s in g B  | [ 9 ] .   |         |                     |                  |                   |
| T h | e o r e m | 4 . 1     | a p p lie | s t o g  | iv e , f | o r r >     | ,         |               |             |           |         |                     |                  |                   |
3
|     |       |           |                |                |              |                        |                |         | Theorem | 5.2. |       |                               |             |                   |
| --- | ----- | --------- | -------------- | -------------- | ------------ | ---------------------- | -------------- | ------- | ------- | ---- | ----- | ----------------------------- | ----------- | ----------------- |
|     |       |           |                |                |              |                        |                |         |         |      | F o r | a n y (cid:12) x e d (cid:28) | > 1 , t h e | b r a n c h i n g |
|     | P r o | b f N ~ + | ( k ) (cid:21) | r k g (cid:20) | (cid:28) k e | x p ( (cid:0) (cid:11) | ( 1 + (cid:14) | ) k ) : |         |      |       |                               |             |                   |
(cid:28)
|     |     |     |     |     |     |     |     |     | p r o c e s s | B [ 9 ] | h a s |     |     |     |
| --- | --- | --- | --- | --- | --- | --- | --- | --- | ------------- | ------- | ----- | --- | --- | --- |
|     | P   | 1   |     |     |     |     |     |     |               |         |       |     |     |     |
|     |     | k   |     |     | k   |     |     |     |               |         |       |     |     |     |
S in c e k = 1 (cid:28) e x p ( (cid:0) (cid:11) ( 1 + (cid:14) ) ) c o n v e r g e s , w e c o n - (cid:0) (cid:1)
|     |     |     |     |     |     |     |     |     |     |     |     | 4 (cid:0) k ~ (cid:0) |     |     |
| --- | --- | --- | --- | --- | --- | --- | --- | --- | --- | --- | --- | --------------------- | --- | --- |
c lu d e t h a t , w it h p r o b a b ilit y o n e , lim N (cid:28) ( k ) = 0 ;
k ! 1 3
|     |     |     |     |     |       |     |     | (5.2) |     |     | (cid:0) | (cid:1) (cid:0) k |     |     |
| --- | --- | --- | --- | --- | ----- | --- | --- | ----- | --- | --- | ------- | ----------------- | --- | --- |
|     |     |     |     | ~ + | 1 = k |     | 4   |       |     |     |         | 4 ~ +             |     |     |
lim s u p ( N (cid:28) ( k ) ) (cid:20) (cid:26) = lim 3 N (cid:28) ( k ) = + 1 :
|     |     |     | k ! 1 |     |     |     | 3   |     |     |     | k ! 1 |     |     |     |
| --- | --- | --- | ----- | --- | --- | --- | --- | --- | --- | --- | ----- | --- | --- | --- |

204 ExperimentalMathematics,Vol.4(1995),No.3
Proof.
m
L e t W , f o r m m o d 9 , e n u m e r a t e t h e n u m - k
b e r o f le a v e s o f t y p e m o f a r a n d o m t r e e o f d e p t h k
d r a w n f r o m B [ 9 ] , w it h r o o t n o d e d r a w n u n if o r m ly
f r o m f 1 ; 2 ; 4 ; 5 ; 7 ; 8 g . S e t
1 2 4 5 7 8
W : = ( W ; W ; W ; W ; W ; W ) ; k k k k k k k
1 2 4 5 7 8 s o t h a t X = W + W + W + W + W + W . k k k k k k k
L e t w d e n o t e t h e p r o b a b ilit y d is t r ib u t io n o f t h e k 4 (cid:0) k r a n d o m v e c t o r ( ) W . N o w E [ X lo g X ] < 1 , k 1 1 3
h e n c e t h e K e s t e n { S t ig u m t h e o r e m a p p lie s t o s h o w
t h a t t h e d is t r ib u t io n s w c o n v e r g e w e a k ly t o a lim - k
it in g d is t r ib u t io n w , w h ic h is o f t h e f o r m 1
w = w (cid:1) v ; 1
w h e r e v is a c o n s t a n t v e c t o r a n d w is a o n e - d im e n -
s io n a l p o s it iv e r a n d o m v a r ia b le t h a t is a b s o lu t e ly
c o n t in u o u s , e x c e p t f o r a p o s s ib le j u m p a t t h e o r i-
g i n . ( T h e j u m p a t t h e o r ig in r e p r e s e n t s t h e p r o b a -
b ilit y o f e x t in c t io n . ) F u r t h e r m o r e v is t h e ( u n iq u e )
le f t e ig e n v e c t o r c o r r e s p o n d in g t o t h e m a x im a l r e a l
e ig e n v a lu e (cid:26) o f t h e m e a n m a t r ix M o f t h e G a lt o n {
W a t s o n p r o c e s s ; in o u r c a s e M is g iv e n in ( 5 . 1 ) ,
a n d v = e = ( 1 ; 1 ; : : : ; 1 ) .
T h e c o n d it io n a l d is t r ib u t io n
w : = f w j in it ia l t y p e i g i
h a s e x p e c t a t io n
E [ w j in it ia l t y p e i ] = u ; i
w h e r e u is a r ig h t e ig e n v e c t o r o f M , a n d t h e j u m p
q a t t h e o r ig in d e p e n d s o n t h e t y p e i . T h e q a r e i i
j u s t p r o b a b ilit ie s o f e x t in c t io n , s o in t h e c a s e o f
B [ 9 ] t h e r e a r e n o j u m p s ( a ll q = 0 ) , a n d e a c h i
c o n d i t i o n a l d i s t r i b u t i o n w i s s t r i c t ly p o s i t i v e o n i
+ R , b y [ A t h r e iy a a n d N e y 1 9 7 2 , x V . 6 , T h e o r e m
2 ( iv ) ] . ( A d e t a ile d p r o o f o f t h e p o s it iv it y o f w f o r
t h e s in g le - t y p e G a lt o n { W a t s o n p r o c e s s a p p e a r s in
[ A t h r e iy a a n d N e y 1 9 7 2 , x I I . 5 , T h e o r e m 2 ] . S e e
a l s o [ K e s t e n a n d S t ig u m 1 9 6 6 , L e m m a 7 ] . )
N o w t h e r a n d o m v a r ia b le s
(cid:0) k (cid:0) (cid:0) k + 4 4 ~ ~ ( ) N ( k ) a n d ( ) N ( k ) (cid:28) (cid:28) 3 3
s
t
(
e
f
a
T
a m p le
h a t is
" ; 1 (cid:0)
n o u g h
o llo w s
s k !
h e o r e
v a lu e s in t h e
, v a lu e s t h a t
" ) in t h e c u m
k . S in c e t h e w
f r o m t h e s t r ic
1 , w e h a v e
(cid:0) (cid:1) (cid:0) k 4 3
(cid:0) (cid:1) (cid:0) k 4 3
m 5 . 2 f o llo w s .
t a ils o f t h e
lie o u t s id e
u la t iv e d is t
c o n v e r g e k
t p o s it iv it y
(cid:0) ~ N ( k ) ! 0 (cid:28)
+ ~ N ( k ) ! 1 (cid:28)
d is t
a n y
r ib u
w e a
o f w
;
:
r ib u
(cid:12) x
t io n
k ly
o n
t
e
t
io
d
f o
o
R
n
r
r
w
+
s w , k
e g io n
la r g e
, it 1
t h a t ,
(cid:3)
6. AVERAGELEAFCOUNTSANDCONJECTUREC
W e r e t u r n t o t h e s t u d
(cid:13) u c t u a t io n s in t h e le a
b y t h e b r a n c h in g p a t t
it s (cid:12) r s t j le v e ls . T h a t
s iz e o f p r u n e d 3 x + 1
lie s in a (cid:12) x e d c o n g r u
e x p e c t e d v a lu e is
(cid:3) j E [ l m o d 3 ] : = k
f o r j (cid:21) 1 .
y o f
f c o u
e r n a
is , w
t r e e s
e n c e
j (cid:0) ( k 3
3
n
t
e
+
#
x + 1 t r e e s , a n d s t u d y
t s o f s u c h t r e e s c a u s e d
t h e b a s e o f t h e t r e e , in
e s t im a t e t h e e x p e c t e d
(cid:3)
T ( a ) w h o s e r o o t n o d e k
j
c la s e l m o d 3 . T h is
X
(cid:3) 1 ) N ( a ) k
k + 1
a m o d 3
j a (cid:17) l m o d 3
Theorem6.1.
i s a
E
p
(cid:3)
k
o s
[ l
i
m
t i v
o
e
d
F
c o
j
3
o
n
]
r
s
=
e a
t a
(
c
n
W
h
t
j
W
[ l
(cid:21)
[
m
l
o
1
m
d
a
o
3
n
d
j
d
3
] +
l
j
]
6(cid:17)
o
0
s u c
( 1 )
m
h
)
(cid:0)
o d
t h a
(cid:1) k 4
3
3
t
t h e r e
(6.1)
a s k ! 1 .
Proof.
j = 0 )
W e w
2
ill
1
(cid:1) 3
k
u s
a
a
e
m
6(cid:17)
t h
X
o d
0 m
e
k + 3
o d
f o
1
3
r
N
m
(cid:3)
k
u
(
la
a )
(
=
c o
(cid:0)
r r
4
3
e
(cid:1)
s
k
p
;
o n d in g t o
(6.2)
w
o
E
h ic
r e m
W
(cid:3) [ l k
h
e
m
3
is
. 1
(cid:12) r
o d
p r
] .
s t
3
o v e d
e s t a
j ] . T
in [ L
b lis h
h e r e
a g
r e
c u
a r ia
c u r s
r s io n
s
io
s
a n
n s
a r
d
e
W
f o
b
r
a
e
s
is s
t h e
e d
1
o
9
q
n
9 2
u a
t h
,
n
e
T h e
t it ie
b o t
-
s
-

ApplegateandLagarias:TheDistributionof3x
+
1Trees 205
t o m
o n l
l (cid:17)
T h is
(cid:3) N ( k
in w
is a n
o f t h
s io n
(cid:3)
E [ l k
b r a n c h in g o f t h e 3 x + 1 t r e e , w h ic h d e p e n d s
m o d 9 , a n d is a s f o llo w s :
1 j j (cid:0) 1 j 2 l m o d 3 ( 2 l (cid:0) 1 ) m o d 3 2 l m o d 3 3
r r r
(cid:1) A
(cid:1) A
(cid:1) A
(cid:1) A
(cid:1) r r A
j j
l m o d 3 l m o d 3
1 ; 4 ; 5 ; 7 m o d 9 l (cid:17) 2 ; 8 m o d 9
g iv e s t h e r e c u r s io n
(cid:1) (cid:0)
(cid:3) (cid:3) 1 ( 2 a (cid:0) 1 ) ; a ) = N ( 2 a ) + ( a m o d 9 ) N k (cid:0) 1 k (cid:0) 1 3
h ic h
(cid:26)
0 if l (cid:17) 1 ; 4 ; 5 ; 7 m o d 9
( l m o d 9 ) : =
1 if l (cid:17) 2 ; 8 m o d 9
in d ic a t o r f u n c t io n f o r t h e p r e s e n c e o f a b r a n c h
e t r e e w it h e d g e la b e l 1 . S u m m in g t h is r e c u r -
k + 1 o v e r a ll a m o d 3 w e g e t , f o r k (cid:21) j (cid:21) 2 ,
j (cid:3) j
m o d 3 ] = E [ 2 l m o d 3 ] k (cid:0) 1
(cid:3) j (cid:0) 1 1
+ ( l m o d 9 ) E [ ( 2 l (cid:0) 1 ) m o d 3 ] : k (cid:0) 1 3
(6.3)
I
T
r
w
W
=
f
r
f
e
o
e
j
h e
c u
h e
e
5
3
r
c u
(cid:21) 2 b u t
E
c a s e j
r s io n s b
(cid:3)
E [ 1 m k
(cid:3)
E [ 2 m k
r e ( 6 . 2 )
(cid:3) h a v e E 1 (cid:0) (cid:1)
5 4
= 4 3
l = 1 ; 2
r r e n c e s
1 (cid:20) k < j t h e n
(cid:3) j (cid:3)
[ l m o d 3 ] = E [ l m o d k k
= 1 m u s t b e t r e a t e d s e
e c o m e
(cid:3)
o d 3 ] = E [ 2 m o d 3 ] ; k (cid:0) 1
(cid:3)
o d 3 ] = E [ 1 m o d 3 ] + k (cid:0) 1
w a s u s e d t o o b t a in t h e
(cid:0) (cid:1)
4 3 a n [ 1 m o d 3 ] = 1 = 4 3
, f r o m w h ic h w e d e d u c e (cid:0) (cid:1) (cid:3) 4
E [ l m o d 3 ] = w ( k ) l k 3
, in w h ic h w ( k ) a n d w 1
3
w ( k (cid:0) 1 ) ; w ( k ) = 2 1 4
3 1
w ( k ) = w ( k (cid:0) 1 ) + 2 1 4 2
k
3
p a
2
3
la
d
k
( 2
:
] :
r a t e ly . T
(cid:0) (cid:1) k (cid:0) 1 4
; 3
s t e q u a t io
(cid:3) E [ 2 m o d 1
k ) o b e y t
h
n
3
h
e
.
]
e
T
o
h
n
is
e e
y
a
ie ld
s ily
s
d
w
e d
( 2
u
w
w
k )
c e s
( k 1
( k 2
=
)
)
=
=
9
1 6 w
6
7
8
7
2
+
+
( k
O
O
(cid:0)
(cid:0)
(cid:0)
(cid:0)
(cid:0)
2
3
4
3
4
)
(cid:1)
(cid:1)
+
k
k
(cid:1)
(cid:1)
;
:
1
2 , f r o m w h ic h
(6.4)
N o
W
w
[
(
1
6 .
m
1 )
o d
f o
3
llo
] =
w s
6
7
f o r
a
j
n
=
d
1 w
W
it
[
h
2 m o d 3 ] =
8
7
:
(6.5)
in
e q
W
F o
j
u a
[ l
r
a
t
m
j
s
io
o
+
(cid:21)
t h
n s
d
e
3
2 ,
u
j
]
( l
le t
n iq
=
m o
W
u e
(cid:0)
3
W 4
d 9
[ l m o d
s o lu t io
[ 2 l m
1
) W [ (
3
3
n
o
2
j
d
l
]
t
(cid:0)
b e d e
o t h e
j
3 ]
1 ) m
(cid:12)
s
o
n
y
d
e
s
d
t e
j
3
r
m
(cid:0)
e
1
c u r
o f
(cid:1)
] :
s iv
lin
e
e
ly
a r
(6.6)
1 j (cid:0) 1
( 2 l (cid:0) 1 ) m o d 3 ] a r e k n o w n , T h e q u a n t it ie s W [
3
3
P , w h e r e a n d t h is lin e a r s y s t e m h a s m a t r ix I (cid:0) 4
P is a c e r t a in p e r m u t a t io n m a t r ix , w h ic h is c le a r ly
(cid:0) (cid:1) 2 3 3 3 (cid:0) 1
in v e r t ib le s in c e ( I (cid:0) + (cid:1) (cid:1) (cid:1) . P ) = I + P + P 4 4 4
j
N e x t , d e (cid:12) n e t h e q u a n t it ie s (cid:1) [ l m o d 3 ] b y k
(cid:0) (cid:1) (cid:0) (cid:1) k (cid:3) j j j 4
E [ l m o d 3 ] = W [ l m o d 3 ] + (cid:1) [ l m o d 3 ] ; k k 3
a n d s e t
(cid:12) (cid:12)
j j (cid:22) (cid:12) (cid:12) (cid:1) [ 3 ] : = m a x (cid:1) [ l m o d 3 ] : k k
l6(cid:17) 0 m o d 3
W e c la im t h a t t h e r e a r e p o s it iv e c o n s t a n t s c s u c h j
t h a t
(cid:1) (cid:0) k j 7 (cid:22) : (cid:1) [ 3 ] (cid:20) c k j 8 (6.7)
I f
in
f o
k
A
1
j
(cid:1)
s o , t h e n ( 6 . 1 ) f o llo w s .
F o r j = 1 t h is h o ld s f o r a ll k (cid:21) 1 b y ( 6 . 4
g a s u it a b le v a lu e f o r c . 1
W e p r o v e ( 6 . 7 ) f o r j (cid:21) 2 b y in d u c t io n o n
r e a c h j w e v e r if y it f o r a ll k b y in d u
(cid:21) 1 . T h e c o n s t a n t s c a r e d e (cid:12) n e d r e c u r j
(cid:0) (cid:0) (cid:1) (cid:1) k j 8 (cid:22) c = m a x 6 c ; m a x (cid:1) [ 3 ] j j (cid:0) 1 k 7 1 (cid:20) k (cid:20) j
s s u m e ( 6 . 7 ) is t r u e f o r j (cid:0) 1 a n d a ll k . F
(cid:20) k < j , ( 6 . 7 ) h o ld s b y t h e d e (cid:12) n it io n o
(cid:21) k , t h e r e c u r s io n s ( 6 . 3 ) g iv e
(cid:0)
j j 3
(cid:1) [ 2 l m o d 3 ] [ l m o d 3 ] = k (cid:0) 1 k 4
1
( 2 l (cid:0) 1 ) m o + ( l m o d 9 ) (cid:1) [ k (cid:0) 1 3
) , c h o o s -
j , w h e r e
c t io n o n
s iv e ly b y
:
o r j a n d
f c . F o r j
(cid:1)
j (cid:0) 1
d 3 ] :

206 ExperimentalMathematics,Vol.4(1995),No.3
I
T
s
(
"
T
s
w
n p a r t ic u la r t h e r e c u r s io n s y ie ld t h e in e q u
j j j (cid:0) 1 3 3 (cid:22) (cid:22) (cid:22) (cid:1) [ 3 ] (cid:20) (cid:1) [ 3 ] + (cid:1) [ 3 ] : k k (cid:0) 1 k (cid:0) 1 4 4
h is g iv e s , b y t h e in d u c t io n h y p o t h e s is ,
(cid:1) (cid:1) (cid:0) (cid:0) (cid:0) k (cid:0) 1 k (cid:0) 1 j 3 7 7 3 (cid:22) c + c (cid:20) c (cid:1) [ 3 ] (cid:20) j j (cid:0) 1 j k 4 8 4 8
in c e c (cid:21) 6 c , c o m p le t in g t h e in d u c t io j j (cid:0) 1 (cid:1) (cid:0)
3 ( 1 + " ) k j (cid:22) ) O n e c a n p r o v e t h a t (cid:1) [ 3 ] is O ( k 4
> 0 , b y a s im ila r a r g u m e n t . )
j
h e d e n s it ie s W [ l m o d 3 ] a r e d e t e r m in e d
i v e ly b y s o lv in g t h e lin e a r s y s t e m ( 6 . 6 ) . F o
e o b t a in
3 4 5 6 4 6 0 8
W [ 1 m o d 9 ] = ; W [ 2 m o d 9 ] = ; 3 3 6 7 3 3 6 7
3 2 5 8 4 3 4 4 W [ 4 m o d 9 ] = ; W [ 8 m o d 9 ] = ;
3 3 6 7 3 3 6 7
2 5 9 2 1 9 4 4
; W [ 5 m o d 9 ] = : W [ 7 m o d 9 ] =
3 3 6 7 3 3 6 7
a lit y
(cid:1) k 7 ; 8
n s t
f o r a
r e c
r j =
9
> =
>
;
e p .
n y
(cid:3)
u r -
2 ,
(6.8)
W
f o
W
[ l
r m
e
m
u
n
o
la
o
d
w
3
2
s h
j
]
1
(cid:1) 3
o w
s a
j (cid:0)
t
1
, f o r
is f y ,
X
l m o l6(cid:17) 0 m
la t
f o r
j d 3 o d 3
e r
a
W
u
ll
[
s
j
l
e
m
,
(cid:21)
o
t h
1
d
a
,
3
t
t
j
t h
h e
] =
e
m
1
q
e
:
u
a
a
n
n t
v
it ie
a lu
s
e
(6.9)
T h is h o ld s f o r j = 1 b y ( 6 . 5 ) . F o r j
j
u p ( 6 . 6 ) o v e r a ll l m o d 3 w e g e t
X X
j 1 3
W [ l m o d 3 ] = W
4 4
j 0 j (cid:0) 1 l m o d 3 l m o d 3
0 l6(cid:17) 0 m o d 3 l 6(cid:17) 0 m o d 3
N o w ( 6 . 9 ) f o llo w s b y in d u c t io n o n
le f t - h a n d s id e e q u a ls , b y t h e e q u a t io
X 1 0 j (cid:0)
W [ l m o d 3
j (cid:0) 2 2 (cid:1) 3
0 j (cid:0) 1 l m o d 3
0l 6(cid:17) 0 m o d 3
j
U s in g t h e q u a n t it ie s W [ l m o d 3 ]
a s y m p t o t ic b o u n d s o n t h e n u m b e r o
t r e m a l t r e e s .
(cid:21) 2 , s u m m in g
0 j (cid:0) 1
[ l m o d 3 ] :
j , b e c a u s e it s
n j u s t g iv e n ,
1
] = 1 :
w e c a n o b t a in
f le a v e s in e x -
Corollary6.2.
j (cid:21) 1 ,
lim
k !
lim
k !
w
s u
1
in
1
e
p
f
h
D
D
a v
+
(cid:0)
L
e
( k
( k
e t
)
)
D
(cid:21)
(cid:20)
(cid:6)
W
W
( k
+
j
(cid:0)
j
) =
: =
: =
(cid:0)
l6(cid:17)
l6(cid:17)
4
3
m
0
m
0
(cid:1) (cid:0) k
a x
m o d
in
m o d
N
3
3
(cid:6)
W
W
( k
[ l
[ l
) .
m
m
F
o
o
o
d
d
r
3
3
e a
j
] ;
j
] :
c h
Proof.
in
T
m
e
h
I
u
q
e
n
s
E x t r e m e v a lu e s o
u a lit ie s in r e la t io n
lim it j ! 1 in C o
+
lim s u p D ( k ) (cid:21)
k ! 1
(cid:0)
lim in f D ( k ) (cid:20) k ! 1
o r d e r f o r C o n j e c t u
t s a t is f y
(cid:0)
0 < W < 1
n le a f c o u n t
t o m e a n v a
r o lla r y 6 . 2
+
W : = lim 1
j !
(cid:0)
W : = lim 1 j !
# r e C t o h o
+
1 < W < 1
s s a t is f y
lu e s .
y ie ld s
+
s u p W j
1
(cid:0)
in f W j 1
+ ld , W 1
1 :
:
a
o
;
n
b v
d
io
W
u s
(cid:3)
(cid:0) 1
(6.10)
T h is is u n p r o v e d , b u t w o u ld f o llo w f r o m t h e L im it
F u n c t io n C o n j e c t u r e s t a t e d b e lo w .
(cid:0)
T a b le 3 p r e s e n t s d a t a o n t h e e x t r e m e v a lu e s W j
+ a n d W , a s w e ll a s o n t h e q u a n t it ie s j
(cid:12) (cid:12) + j 0 j (cid:12) (cid:12) (cid:17) : = m a x W [ l m o d 3 ] (cid:0) W [ l m o d 3 ] j 0 j (cid:0) 1 l(cid:17) l m o d 3
(cid:0) +
w h ic h b o u n d h o w f a s t W a n d W a r e c h a n g in g j j
j
a s j ! 1 . I t a ls o g iv e s t h e q u a n t it ie s l m o d 3
(cid:0) +
, w i t h l e x p r e s s e d in b a s e 3 , a n d W a t t a in in g W j j
+ j (cid:0) 1
. a s w e ll a s l m o d 3 a t t a in in g (cid:17) j
O n c o m p a r in g t h e v a lu e s in T a b le 3 w it h t h e e x -
+ (cid:0)
t r e m e d e n s it ie s D ( k ) a n d D ( k ) in T a b le 1 , w e s e e
+ (cid:0)
t h a t b y k = 9 t h e v a lu e s W a n d W s e e m t o b e
a c c o u n t in g f o r n e a r ly a ll o f t h e o b s e r v e d v a r ia t io n
(cid:0) + (cid:0) (cid:0)
in D ( k ) a n d D ( k ) . ( N o t e t h a t W < D ( 8 ) ; 8
(cid:0) is a n a s y m p - t h is is n o t c o n t r a d ic t o r y b e c a u s e W 8
t o t ic lim it a s k ! 1 . H o w e v e r w e m u s t h a v e
3 (cid:0) (cid:3) 8 8
D ( 8 ) (cid:20) m in E [ l m o d 3 ] ( ) . ) l 8 4
T h e d a t a in T a b le 3 s u g g e s t t h a t t h e q u a n t it ie s
j
W [ l m o d 3 ] m a y e x p la in a ll t h e e x t r e m a l v a r ia -
t io n in le a f c o u n t s iz e s in a n a s y m p t o t ic s e n s e . W e
t h e r e f o r e p r o p o s e t h e f o llo w in g c o n j e c t u r e .

ApplegateandLagarias:TheDistributionof3x
+
1Trees 207
1
1
j
1
2
3
4
5
6
7
8
9
0
1
m
2
in
2
1 2
1 2
l
2
2
2
2
( m
2
1 0
1 0
1 0
1 0
1 0
0
0
0
0
0
0
0
o
2
2
2
2
2
2
2
2
d
2
2
2
2
2
2
2
2
2
2
2
2
2
2
2
2
2
2
2
3
1
1
1
1
1
1
1
1
1
1
1
j
)
3
3
3
3
3
3
3
3
3
3
3
0
0
0
0
0
0
0
0
0
0
0
W
:8
:5
:5
:5
:5
:5
:4
:4
:4
:4
:4
(cid:0)
j
5
7
2
1
0
0
9
9
9
9
9
7
7
8
7
4
3
8
7
4
3
1
m
2
a
0
0
x
2
2
2
l
1
2 1
0 2
0 2
0 2
( m
1
2 1
2 1
2 1
0 2
0 2
0 2
o
0
2
2
2
2
0
0
0
d
2
2
1
1
1
1
2
2
2
0
0
0
2
2
2
2
0
0
0
3
2
2
2
2
2
2
2
2
2
2
2
j
3
3
3
3
3
3
3
3
3
3
3
)
1
1
1
1
1
1
1
1
1
1
1
W
:1
:3
:4
:5
:6
:6
:6
:6
:7
:7
:7
+
j
4
6
9
6
1
4
7
9
0
1
2
3
9
3
1
1
9
2
0
4
4
1
m a x
2
2 2
l
2
2
2
(
2
2
2
2
m
2
2
2
2
2
2
2
2
2
2
2
o
2
2
2
2
2
2
2
d
2
2
2
2
2
2
2
2
3
2
2
2
2
2
2
2
2
2
j (cid:0)
{
2 3
2 3
2 3
2 3
2 3
2 3
2 3
2 3
2 3
2 3
1
)
0
0
0
0
0
0
0
0
0
0
0
(cid:17)
:2
:5
:4
:3
:2
:1
:1
:0
:0
:0
:0
+
j
8
9
0
0
0
6
1
8
6
4
3
6
9
7
2
9
6
6
5
2
5
3
TABLE3.
E x t r e m e d e n s it ie s W [l m o d 3
j
].
ExtremalLimitConjecture.
+
lim s u p D ( k ) =
k ! 1
W e o b s e r v e t h
h a s a r e g u la r s t r
la t e t o a f u n c t io n
in v e r t ib le 3 - a d ic
(cid:2)
Z = f (cid:11) 3
a s w e n o w s h o w .
w it h t h e 3 - a d ic m
(cid:2) 2
(cid:22) ( Z ) = . 3 3
+ (cid:0)
D ( k ) a n d D ( k )
+ (cid:0)
W a n d lim in f D ( k ) = W 1
k ! 1
a t t h e r e c u r s io n f o r W [ l m
u c t u r e . T h e s e q u a n t it ie s in
d e (cid:12) n e d a lm o s t e v e r y w h e r e
in t e g e r s
2 Z : (cid:11) (cid:17) 1 o r 2 m o d 3 g ; 3
(cid:2)
a s a m e a s u r e W e v ie w Z 3
e a s u r e (cid:22) w it h (cid:22) ( Z ) = 1 , s 3
s a t i s f y
(cid:0)
. 1
j o d 3 ]
t e r p o -
o n t h e
s p a c e
o t h a t
Theorem6.3.
t h e li m i t
W
F
1
o r
( (cid:11)
(cid:22)
)
- a
: =
lm o s
lim j ! 1
t a
W
l l (cid:11)
[ (cid:11)
=
m
P
o d
1 j =
j
3
0
]
a j 3 j 2 Z (cid:2) 3 ,
(6.11)
e x i s t s .
Proof.
L
a b ilit y
(cid:2)
W : Z j 3
a n d v ie
w it h r e
is a m a
j (cid:21) 1 g
e t
m
!
w
s p
r t
w
(cid:2)
(cid:22)
e a s
R
f W
e c t
in g
it h
3
= 2
u r e .
b y
W ( j
: j j
t o (cid:22)
a le w
F = j
(cid:22) , s o t h
D e (cid:12) n e
(cid:11) ) : = W
(cid:21) 1 g a s
(cid:2)
. W e
it h r e s p
f r e s id
(cid:2) (cid:2)
a t (cid:22) ( Z 3
f o r j (cid:21)
[ (cid:11) m o d 3
r a n d o m
c la im t h a
e c t t o t h
u e c la s s e s
)
1
j
v
t
e
=
t
] ;
a r
f
(cid:27)
m
1 is a
h e f u n
ia b le s
W : j j
- (cid:12) e ld s
j
o d 3 g
p
c t
o n
(cid:21)
f
.
r o b -
io n s
(cid:2)
Z 3
1 g
F : j
T h e
m
(cid:11)
w
a
m
h
r t in
o d
ic h
2
X
1
3
k =
g
3
E
is
0
a le
j
,
[ W
e q
W
p r o p e r
( (cid:12) ) j + 1
u iv a le n
[ (cid:11) + k (cid:1)
t y
j (cid:12)
t t
j
3
is
(cid:17)
o
m
t h
(cid:11)
o d
a t
m
3
,
o
j +
f o r e a c
j d 3 ] =
1
] = W
h
W
[ (cid:11)
r e s
( j
m
id
(cid:11)
o
u
) ;
d
e
3
c la
j
] :
s s
(6.12)
T
T
t
X
o e
X
h e
h a t
[ l
s t a b lis h ( 6 . 1
j
[ l m o d 3 ] : =
r e c u r s io n ( 6
j
f o r l m o d 3
j + 1
m o d 3 ] =
+ ( l m o
2 ) ,
W
. 6 )
+ 1
,
(cid:0)
3
X
4
d 9
w e
[ l m
f o r
g iv
[ 2
) X
d e (cid:12) n e
j
o d 3
l m o d
e s
l m o d
1 ( 2 l (cid:0) [
3
]
3
(cid:0)
3
j
1
W
j , s
+ 1
]
) m
[
u
o
l
b
d
m
t r
3
o
a
j
d
c t
(cid:1) ]
3
e
:
j
d
(cid:0) 1
f
] :
r o m
(6.13)
W e
A
n
[ l
o
m
w
o
p
d
r o
3
v
j +
e
1
b
]
y
: =
in
X
k
d
2
=
u
0
c
X
t io
[ l
n
+
o n
k (cid:1)
j
3
(cid:21)
j m
1
o
t
d
h a
3
t
j + 1 ] = 0
(6.14)
f
d
s
g
A
o r a ll l
ir e c t c
t e p , ( 6
iv e s
[ l m o d
m
o
.
m
1
3
o
3
j
d
p
)
+
j + 1
3 .
u t a t io
s u m m
1 3
] =
4
+
T h e b a s e c a s e j =
n , u s in g ( 6 . 8 ) . F o r
j
e d o v e r l , l + 3 ,
(cid:0)
j + 1
A [ 2 l m o d 3 ]
1
( 2 l ( l m o d 9 ) A [ 3
1
t
a
(cid:0)
is
h e
n d
1 )
v e
in
l
m
r i(cid:12)
d u
+
o d
e d
c t
2
3
b y
io n
j
(cid:1) 3
(cid:1)
j
] :

208 ExperimentalMathematics,Vol.4(1995),No.3
|     |     | 1   |     | j   |     |     |     |     | (cid:2) |     |     |     |     |
| --- | --- | --- | --- | --- | --- | --- | --- | --- | ------- | --- | --- | --- | --- |
T h e la s t t e r m A [ ( 2 l (cid:0) 1 ) m o d 3 ] v a n is h e s b y t h e S in c e Z 3 is c o m p a c t , t h is c o n j e c t u r e a ls o im p lie s
3
| in d u c t | io n h y p | o t h e s | is , s o t h | e e q u a | t io n b | e c o m e | s t h e | t h a t |     |     |     |     |     |
| ---------- | ---------- | --------- | ------------ | --------- | -------- | --------- | ------- | ------- | --- | --- | --- | --- | --- |
in v e r t ib le lin e a r s y s t e m W + = s u p W ( (cid:11) ) < 1
|     |     |     |     |     |     |     |     |     |     | 1   | 1   |     |     |
| --- | --- | --- | --- | --- | --- | --- | --- | --- | --- | --- | --- | --- | --- |
(cid:2)
|     |             |     | (cid:0)     |       | (cid:1) |     |     |       |     |     | (cid:11) 2 Z 3 |     |     |
| --- | ----------- | --- | ----------- | ----- | ------- | --- | --- | ----- | --- | --- | -------------- | --- | --- |
|     |             | 3   |             | j + 1 |         |     |     |       |     |     |                |     |     |
|     | ( I (cid:0) | 4 P | ) A [ l m o | d 3   | ] = 0   | :   |     | a n d |     |     |                |     |     |
(cid:0)
|     |     |     |     |     |     |     |     |     |     | W 1 | = in f W 1 | ( (cid:11) ) > 0 : |     |
| --- | --- | --- | --- | --- | --- | --- | --- | --- | --- | --- | ---------- | ------------------ | --- |
T h is g iv e s ( 6 . 1 4 ) . S u b s t it u t in g t h e d e (cid:12) n it io n o f (cid:11) 2 Z (cid:2)
3
j + 1
| X [ l m | o d 3 | ] in ( | 6 . 1 4 ) g iv | e s ( 6 . 1 | 2 ) ; h | e n c e f | W j : |        |           |           |                     |           |                          |
| ------- | ----- | ------ | -------------- | ----------- | ------- | --------- | ----- | ------ | --------- | --------- | ------------------- | --------- | ------------------------ |
|         |       |        |                |             |         |           |       | S in c | e ( 6 . 1 | 5 ) a n d | ( 6 . 1 6 ) im p ly | t h a t W | ( (cid:11) ) c a n n o t |
1
| j (cid:21) 1 g | is a m  | a r t in g | a le .       |             |        |     |     |       |         |             |                    |               | (cid:0)   |
| -------------- | ------- | ---------- | ------------ | ----------- | ------ | --- | --- | ----- | ------- | ----------- | ------------------ | ------------- | --------- |
|                |         |            |              |             |        |     |     | b e t | h e c o | n s t a n t | f u n c t io n 1 , | w e m u s t h | a v e W < |
| T h e          | m e a n | v a lu e   | f o r m u la | ( 6 . 9 ) g | iv e s |     |     |       |         |             |                    |               | 1         |
+
|     |     |     |     |     |     |     |     | 1 < | W 1 , | a n d ( 6 . | 1 0 ) f o llo w s . | T h u s t h e L | im it F u n c - |
| --- | --- | --- | --- | --- | --- | --- | --- | --- | ----- | ----------- | ------------------- | --------------- | --------------- |
Z
(cid:2) (cid:3) t io n C o n j e c t u r e a n d t h e E x t r e m a l L im it C o n j e c -
(cid:2)
E j W j j = E [ W j ] = W j ( (cid:11) ) d (cid:22) ( (cid:11) ) = 1 #
|     |     |     |     | (cid:2) |     |     |     | t u r e | t o g e | t h e r im | p ly C o n j e c t u | r e C . |     |
| --- | --- | --- | --- | ------- | --- | --- | --- | ------- | ------- | ---------- | -------------------- | ------- | --- |
Z 3
|                  |                  |          |               |           |           |           |         | F      | in a lly   | , w e n o | t e s o m e r e s e  | m b la n c e o f | t h e r e c u r - |
| ---------------- | ---------------- | -------- | ------------- | --------- | --------- | --------- | ------- | ------ | ---------- | --------- | -------------------- | ---------------- | ----------------- |
| f o r j (cid:21) | 1 . N o          | w t h    | e M a r t in  | g a le C  | o n v e r | g e n c e | T h e - |        |            |           |                      |                  |                   |
|                  |                  |          |               |           |           |           |         | s io n | ( 6 . 6 )  | t o t h e | K r a s ik o v in    | e q u a lit ie s | s t u d ie d in   |
| o r e m          | [ B illin g      | s le y 1 | 9 7 9 , T h   | e o r e m | 3 5 . 4 ] | a p p lie | s t o   |        |            |           |                      |                  |                   |
|                  |                  |          |               |           |           |           |         | [ A p  | p le g a t | e a n d   | L a g a r ia s 1 9 9 | 5 b ] .          |                   |
| f W j :          | j (cid:21) 1 g , | s o t h  | e t h e o r e | m f o llo | w s .     |           | (cid:3) |        |            |           |                      |                  |                   |
ACKNOWLEDGEMENT
| W e m | a y d e (cid:12) | n e t h | e lim it | f u n c t io | n W 1 | ( (cid:11) ) f | o r a ll |     |     |     |     |     |     |
| ----- | ---------------- | ------- | -------- | ------------ | ----- | -------------- | -------- | --- | --- | --- | --- | --- | --- |
(cid:2)
| (cid:11) 2 Z 3 | b y |     |     |     |     |     |     |     |          |             |                 |                    |                    |
| -------------- | --- | --- | --- | --- | --- | --- | --- | --- | -------- | ----------- | --------------- | ------------------ | ------------------ |
|                |     |     |     |     |     |     |     | W e | a r e in | d e b t e d | t o R . P e m a | n t le f o r s u g | g e s t in g t h e |
j
W 1 ( (cid:11) ) = lim s u p W [ (cid:11) m o d 3 ] : m e t h o d u s e d t o p r o v e T h e o r e m 4 . 1 . W e t h a n k J .
j ! 1
|           |              |            |             |          |     |          |         | A . R | e e d s | a n d t h | e r e f e r e e f o r | h e lp f u l c o m | m e n t s . |
| --------- | ------------ | ---------- | ----------- | -------- | --- | -------- | ------- | ----- | ------- | --------- | --------------------- | ------------------ | ----------- |
| H e r e W | ( (cid:11) ) | (cid:21) 0 | a n d t h e | v a lu e | + 1 | is a llo | w e d . |       |         |           |                       |                    |             |
1
REFERENCES
| T h e M | a r t in g a | le C o | n v e r g e n | c e T h e | o r e m | a ls o g | iv e s |     |     |     |     |     |     |
| ------- | ------------ | ------ | ------------- | --------- | ------- | -------- | ------ | --- | --- | --- | --- | --- | --- |
Z
|     |     |     |     |     |     |     |     | [A p p | le g a t e | a n d L a | g a r ia s 1 9 9 5 a ] | D . A p p le g a | t e a n d J . C . |
| --- | --- | --- | --- | --- | --- | --- | --- | ------ | ---------- | --------- | ---------------------- | ---------------- | ----------------- |
(cid:2)
| E   | [ W 1 ] = |     | W 1 ( (cid:11) ) | d (cid:22) ( (cid:11) ) |     |     |     |     |     |     |     |     |     |
| --- | --------- | --- | ---------------- | ----------------------- | --- | --- | --- | --- | --- | --- | --- | --- | --- |
(cid:2) L a g a r ia s , \ D e n s it y b o u n d s f o r t h e 3 x + 1 p r o b le m , I :
Z 3
(cid:2) (cid:3) (cid:2) (cid:3) (6.15) T r e e - s e a r c h m e t h o d " , M a t h . C o m p . 6 4 ( 1 9 9 5 ) , 4 1 1 {
|     | =   | E j | W 1 j = | E j W 1 | j = 1 | :   |     | 4   | 2 6 . |     |     |     |     |
| --- | --- | --- | ------- | ------- | ----- | --- | --- | --- | ----- | --- | --- | --- | --- |
T h e d a t a in T a b le 3 s u g g e s t t h a t (cid:17) + t e n d s t o 0 [A p p le g a t e a n d L a g a r ia s 1 9 9 5 b ] D . A p p le g a t e a n d J . C .
j
|     |     |     | P 1 | +   |     |     |     |     |     |     |     |     |     |
| --- | --- | --- | --- | --- | --- | --- | --- | --- | --- | --- | --- | --- | --- |
r a p id ly e n o u g h t h a t (cid:17) < 1 , in w h ic h c a s e L a g a r ia s , \ D e n s it y b o u n d s f o r t h e 3 x + 1 p r o b le m , I I :
|     |     |     | j = 0 | j   |     |     |     |     |     |     |     |     |     |
| --- | --- | --- | ----- | --- | --- | --- | --- | --- | --- | --- | --- | --- | --- |
j K r a s ik o v in e q u a lit ie s " , M a t h . C o m p . 6 4 ( 1 9 9 5 ) , 4 2 7 {
| W [ (cid:11) m | o d 3 ] | w o u ld | c o n v e r | g e u n if | o r m ly | t o W | 1 ( (cid:11) ) |     |     |     |     |     |     |
| -------------- | ------- | -------- | ----------- | ---------- | -------- | ----- | -------------- | --- | --- | --- | --- | --- | --- |
4 3 8 .
(cid:2)
| f o r a ll | (cid:11) 2 Z 3 | . T h | e r e f o r e w | e p r o p | o s e : |     |     |     |     |     |     |     |     |
| ---------- | -------------- | ----- | --------------- | --------- | ------- | --- | --- | --- | --- | --- | --- | --- | --- |
LimitFunctionConjecture. [A t h r e iy a a n d N e y 1 9 7 2 ] K . B . A t h r e iy a a n d P . E . N e y ,
(cid:2)
T h e f u n c t i o n W 1 : Z 3 ! B r a n c h i n g P r o c e s s e s , S p r in g e r , N e w Y o r k , 1 9 7 2 .
| R i s c o | n t i n u o | u s a n        | d n o n z e | r o , a n d    |       |     |     |          |         |             |                     |                        |                 |
| --------- | ----------- | -------------- | ----------- | -------------- | ----- | --- | --- | -------- | ------- | ----------- | ------------------- | ---------------------- | --------------- |
|           |             |                |             |                |       |     |     | [B illin | g s le  | y 1 9 7 9 ] | P . B illin g s le  | y , P r o b a b i li t | y a n d M e a - |
|           |             |                |             |                | j     |     |     | s u      | r e , W | ile y , N e | w Y o r k , 1 9 7 9 | .                      |                 |
|           | W           | 1 ( (cid:11) ) | = lim W     | [ (cid:11) m o | d 3 ] |     |     |          |         |             |                     |                        |                 |
j ! 1
|             |                      |     |     |     |     |     |     | [B o r | o v k o v | a n d P f e | if e r 1 9 9 3 ] K . | B o r o v k o v a n | d D . P f e if e r , |
| ----------- | -------------------- | --- | --- | --- | --- | --- | --- | ------ | --------- | ----------- | -------------------- | ------------------- | -------------------- |
| f o r a l l | (cid:11) 2 Z (cid:2) | .   |     |     |     |     |     |        |           |             |                      |                     |                      |
3 \ E s t im a t e s f o r t h e S y r a c u s e p r o b le m v ia a p r o b a b ilis -
|         |            |           |              |           |          |         |        | t ic | m o d | e l" , p r e | p r in t , 1 9 9 3 . |     |     |
| ------- | ---------- | --------- | ------------ | --------- | -------- | ------- | ------ | ---- | ----- | ------------ | -------------------- | --- | --- |
| I f t h | is c o n j | e c t u r | e is t r u e | , t h e n | t a k in | g t h e | lim it |      |       |              |                      |     |     |
a s j ! 1 in ( 6 . 6 ) s h o w s t h a t W 1 ( (cid:11) ) s a t is (cid:12) e s t h e [C r a n d a ll 1 9 7 8 ] R . E . C r a n d a ll, \ O n t h e `3 x + 1 '
|              |           |            |     |     |     |     |     | p   | r o b le m | " , M a t | h . C o m p . 3 2 | ( 1 9 7 8 ) , 1 2 8 1 | { 1 2 9 2 . |
| ------------ | --------- | ---------- | --- | --- | --- | --- | --- | --- | ---------- | --------- | ----------------- | --------------------- | ----------- |
| f u n c t io | n a l e q | u a t io n |     |     |     |     |     |     |            |           |                   |                       |             |
(cid:0) (cid:1) [H a r r is 1 9 6 3 ] T . E . H a r r is , T h e T h e o r y o f B r a n c h -
|     | 3   |     |     |     | 1   |     |     |     |     |     |     |     |     |
| --- | --- | --- | --- | --- | --- | --- | --- | --- | --- | --- | --- | --- | --- |
W 1 ( (cid:11) ) = 4 W 1 ( 2 (cid:11) ) +   ( (cid:11) m o d 9 ) W 1 ( 3 ( 2 (cid:11) (cid:0) 1 ) ) : i n g P r o c e s s e s , S p r in g e r , B e r lin , 1 9 6 3 . R e p r in t e d b y
(6.16)
|     |     |     |     |     |     |     |     | D   | o v e r , | N e w Y o | r k , 1 9 8 8 . |     |     |
| --- | --- | --- | --- | --- | --- | --- | --- | --- | --------- | --------- | --------------- | --- | --- |

|     |     |     |     |     | ApplegateandLagarias:TheDistributionof3x |     |     | 1Trees | 209 |
| --- | --- | --- | --- | --- | ---------------------------------------- | --- | --- | ------ | --- |
+
[K e s t e n a n d S t ig u m 1 9 6 6 ] H . K e s t e n a n d B . P . S t ig u m , [M (cid:127)u lle r 1 9 9 1 ] H . M (cid:127)u lle r , \ D a s `3 n + 1 ' P r o b le m " ,
\ A lim it t h e o r e m f o r m u lt id im e n s io n a l G a lt o n { M i t t e i lu n g e n M a t h . G e s . H a m b u r g 1 2 ( 1 9 9 1 ) , 2 3 1 {
| W a t s   | o n p r o c e s s e s | " , A n n . M | a t h . S t a t . 3 7 | ( 1 9 6 6 ) , | 2 5 1 .        |                   |                 |                      |              |
| --------- | --------------------- | ------------- | --------------------- | ------------- | -------------- | ----------------- | --------------- | -------------------- | ------------ |
| 1 2 1 1 { | 1 2 2 3 .             |               |                       |               |                |                   |                 |                      |              |
|           |                       |               |                       |               | [R a w s t h o | r n e 1 9 8 5 ] D | . W . R a w s t | h o r n e , \ I m it | a t io n o f |
[L a g a r ia s 1 9 8 5 ] J . C . L a g a r ia s , \ T h e 3 x + 1 p r o b le m a n it e r a t io n " , M a t h . M a g . 5 8 ( 1 9 8 5 ) , 1 7 2 { 1 7 6 .
a n d it s g e n e r a liz a t io n s " , A m e r . M a t h . M o n t h ly 9 2 [W a g o n 1 9 8 5 ] S . W a g o n , \ T h e C o lla t z p r o b le m " , M a t h .
| ( 1 9 8 5 | ) , 3 { 2 1 . |     |     |     |                |                     |                   |     |     |
| --------- | ------------- | --- | --- | --- | -------------- | ------------------- | ----------------- | --- | --- |
|           |               |     |     |     | I n t e l li g | e n c e r 7 ( 1 9 8 | 5 ) , 7 2 { 7 6 . |     |     |
[L a g a r ia s a n d W e is s 1 9 9 2 ] J . C . L a g a r ia s a n d A . W e is s , [W ir s c h in g 1 9 9 4 ] G . J . W ir s c h in g , \ O n a M a r k o v c h a in
| \ T h e | 3 x + 1 p r o b le | m : T w o s t o | c h a s t ic m o d e | ls " , A n n . |              |                    |                     |                       |             |
| ------- | ------------------ | --------------- | -------------------- | -------------- | ------------ | ------------------ | ------------------- | --------------------- | ----------- |
|         |                    |                 |                      |                | u n d e r ly | in g t h e b a c k | w a r d s S y r a c | u s e a lg o r it h m | " , R e v . |
A p p li e d P r o b . 2 ( 1 9 9 2 ) , 2 2 9 { 2 6 1 . R o u m . M a t h . P u r e A p p l. 3 9 ( 1 9 9 4 ) , 9 1 5 { 9 2 6 .
[L e a v e n s a n d V e r m e u le n 1 9 9 2 ] G . L e a v e n s a n d M . V e r - [W ir s c h in g 1 9 9 5 ] G . J . W ir s c h in g , \ T h e d y n a m ic a l
m e u le n , \ 3 x + 1 s e a r c h p r o g r a m s " , C o m p u t e r s a n d s y s t e m o n t h e n a t u r a l n u m b e r s g e n e r a t e d b y t h e
|         |                       |                      |                     |               | 3 n + 1 | f u n c t io n " , | H a b ilit a t io n | s s c h r if t , K a t | h o lis c h e |
| ------- | --------------------- | -------------------- | ------------------- | ------------- | ------- | ------------------ | ------------------- | ---------------------- | ------------- |
| M a t h | e m a t i c s , w i t | h A p p li c a t i o | n s 2 4 ( 1 9 9 2 ) | , n o . 1 1 , |         |                    |                     |                        |               |
7 9 { 9 9 . U n iv e r s it (cid:127)a t E ic h s t (cid:127)a t t , 1 9 9 5 .
D a v id A p p le g a t e , A T & T B e ll L a b o r a t o r ie s , 6 0 0 M o u n t a in A v e n u e , M u r r a y H ill, N J 0 7 9 7 4 ( d a v id @ r e s e a r c h .a t t .c o m )
J e (cid:11) r e y C . L a g a r ia s , A T & T B e ll L a b o r a t o r ie s , 6 0 0 M o u n t a in A v e n u e , M u r r a y H ill, N J 0 7 9 7 4 ( j c l@ r e s e a r c h .a t t .c o m )
| R e c e iv e | d J u n e 2 0 , 1 9 | 9 4 ; a c c e p t e d | in r e v is e d f o | r m J u ly 9 | , 1 9 9 5 |     |     |     |     |
| ------------ | ------------------- | --------------------- | ------------------- | ------------ | --------- | --- | --- | --- | --- |