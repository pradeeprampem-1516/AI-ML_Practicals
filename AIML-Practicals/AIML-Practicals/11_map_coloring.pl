% Practical 11: Map colouring (Australia) as a CSP with backtracking

colour(red). colour(green). colour(blue).

solve([WA, NT, SA, Q, NSW, V, T]) :-
    colour(WA),
    colour(NT),  NT \= WA,
    colour(SA),  SA \= WA, SA \= NT,
    colour(Q),   Q \= NT, Q \= SA,
    colour(NSW), NSW \= Q, NSW \= SA,
    colour(V),   V \= SA, V \= NSW,
    colour(T).

main :-
    once(solve(S)),
    pairs_keys_values(P, [wa,nt,sa,q,nsw,v,t], S),
    forall(member(R-C, P), format('~w = ~w~n', [R, C])).

:- initialization(main).
