% Practical 9: Hill climbing to maximise f(X) = -(X-3)^2 + 9

f(X, Y) :- Y is -((X - 3) ** 2) + 9.

climb(X, Step, Best) :-
    L is X - Step, R is X + Step,
    f(X, Y), f(L, YL), f(R, YR),
    (   YR > Y, YR >= YL -> climb(R, Step, Best)
    ;   YL > Y           -> climb(L, Step, Best)
    ;   Best = X
    ).

main :-
    climb(-5, 1, X), f(X, Y),
    format('Best X = ~w, f(X) = ~w~n', [X, Y]).

:- initialization(main).
