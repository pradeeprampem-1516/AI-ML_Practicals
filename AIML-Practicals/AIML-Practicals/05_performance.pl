% Practical 5: Classify students as topper, average or fail

marks(rahul, 88).
marks(priya, 92).
marks(aman, 61).
marks(neha, 33).

grade(Name, topper)  :- marks(Name, M), M >= 80.
grade(Name, average) :- marks(Name, M), M >= 40, M < 80.
grade(Name, fail)    :- marks(Name, M), M < 40.

main :-
    forall((marks(N, M), grade(N, G)),
           format('~w (~w marks): ~w~n', [N, M, G])).

:- initialization(main).
