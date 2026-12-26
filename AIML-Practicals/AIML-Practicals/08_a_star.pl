% Practical 8: A* search using f(n) = g(n) + h(n)

edge(s, a, 1).  edge(s, b, 4).  edge(a, b, 2).
edge(a, c, 5).  edge(a, d, 12). edge(b, c, 2).
edge(c, d, 3).

h(s, 7). h(a, 6). h(b, 4). h(c, 2). h(d, 0).

astar(Start, Goal, Path, Cost) :-
    h(Start, H), search([H-0-[Start]], [], Goal, Rev, Cost), reverse(Rev, Path).

search([_-G-[Goal|T]|_], _, Goal, [Goal|T], G) :- !.
search([_-_-[N|_]|Open], Closed, Goal, Path, Cost) :-
    memberchk(N, Closed), !,
    search(Open, Closed, Goal, Path, Cost).
search([_-G-[N|T]|Open], Closed, Goal, Path, Cost) :-
    findall(F-G2-[M,N|T],
            ( edge(N, M, W), \+ memberchk(M, Closed),
              h(M, HM), G2 is G + W, F is G2 + HM ),
            Children),
    append(Open, Children, All),
    keysort(All, Sorted),
    search(Sorted, [N|Closed], Goal, Path, Cost).

main :-
    ( astar(s, d, P, C) -> format('Optimal path: ~w  Cost: ~w~n', [P, C])
    ; writeln('No path') ).

:- initialization(main).
