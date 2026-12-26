% Practical 7: Greedy Best-First Search (expands lowest heuristic first)

edge(s, a).  edge(s, b).  edge(a, c).  edge(a, d).
edge(b, e).  edge(c, g).  edge(e, g).

h(s, 7). h(a, 6). h(b, 4). h(c, 3). h(d, 5). h(e, 2). h(g, 0).

greedy(Start, Goal, Path) :-
    h(Start, H), search([H-[Start]], [], Goal, Rev), reverse(Rev, Path).

search([_-[Goal|T]|_], _, Goal, [Goal|T]) :- !.
search([_-[N|T]|Open], Closed, Goal, Path) :-
    findall(HM-[M,N|T],
            ( edge(N, M), \+ memberchk(M, [N|Closed]), h(M, HM) ),
            Children),
    append(Open, Children, All),
    keysort(All, Sorted),
    search(Sorted, [N|Closed], Goal, Path).

main :-
    ( greedy(s, g, P) -> format('Path: ~w~n', [P]) ; writeln('No path') ).

:- initialization(main).
