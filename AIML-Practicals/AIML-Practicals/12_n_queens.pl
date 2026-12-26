% Practical 12: N-Queens using backtracking

queens(N, Qs) :-
    numlist(1, N, Cols),
    place(Cols, [], Qs).

place([], Qs, Qs).
place(Cols, Placed, Qs) :-
    select(C, Cols, Rest),
    safe(C, Placed, 1),
    place(Rest, [C|Placed], Qs).

safe(_, [], _).
safe(C, [Q|Qs], D) :-
    abs(C - Q) =\= D,
    D1 is D + 1,
    safe(C, Qs, D1).

print_board(Qs) :-
    length(Qs, N),
    forall(member(Q, Qs),
           ( forall(between(1, N, I),
                    ( I =:= Q -> write('Q ') ; write('. ') )),
             nl )).

main :-
    once(queens(8, Qs)),
    format('Solution: ~w~n', [Qs]),
    print_board(Qs).

:- initialization(main).
