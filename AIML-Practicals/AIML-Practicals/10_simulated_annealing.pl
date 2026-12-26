% Practical 10: Simulated annealing compared with hill climbing
% value(X, Score): local maximum at X=2, global maximum at X=8

value(0,1). value(1,4). value(2,6). value(3,3). value(4,2).
value(5,4). value(6,7). value(7,9). value(8,12). value(9,8). value(10,5).

neighbour(X, N) :-
    findall(M, ((M is X-1 ; M is X+1), value(M, _)), Ms),
    random_member(N, Ms).

hill_climb(X, Best) :-
    value(X, V),
    findall(VN-N, ((N is X-1 ; N is X+1), value(N, VN), VN > V), Better),
    (   Better == [] -> Best = X
    ;   max_member(_-Next, Better), hill_climb(Next, Best)
    ).

anneal(X, T, Best, Best) :- T < 0.01, !, value(X, _).
anneal(X, T, Best0, Best) :-
    neighbour(X, N), value(X, V), value(N, VN), value(Best0, VB),
    D is VN - V,
    (   ( D > 0 ; random_float < exp(D / T) ) -> Next = N ; Next = X ),
    ( VN > VB -> Best1 = N ; Best1 = Best0 ),
    T2 is T * 0.99,
    anneal(Next, T2, Best1, Best).

main :-
    hill_climb(0, H), value(H, VH),
    format('Hill climbing:       X=~w score=~w~n', [H, VH]),
    anneal(0, 20.0, 0, S), value(S, VS),
    format('Simulated annealing: X=~w score=~w~n', [S, VS]).

:- initialization(main).
