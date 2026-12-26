% Practical 3: append, reverse, member search and length

my_append([], L, L).
my_append([H|T], L, [H|R]) :- my_append(T, L, R).

my_reverse(L, R) :- rev(L, [], R).
rev([], Acc, Acc).
rev([H|T], Acc, R) :- rev(T, [H|Acc], R).

my_member(X, [X|_]).
my_member(X, [_|T]) :- my_member(X, T).

my_length([], 0).
my_length([_|T], N) :- my_length(T, M), N is M + 1.

main :-
    my_append([1,2,3], [4,5], A), format('Append: ~w~n', [A]),
    my_reverse(A, R), format('Reverse: ~w~n', [R]),
    ( my_member(4, A) -> writeln('4 is in the list') ; writeln('4 is not in the list') ),
    my_length(A, N), format('Length: ~w~n', [N]).

:- initialization(main).
