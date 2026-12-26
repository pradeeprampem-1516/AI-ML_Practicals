% Practical 6: Breadth-First Search for shortest path (fewest edges)

edge(a, b).  edge(a, c).  edge(b, d).  edge(c, e).
edge(d, f).  edge(e, f).  edge(f, g).

connected(X, Y) :- edge(X, Y) ; edge(Y, X).

bfs(Start, Goal, Path) :- search([[Start]], [Start], Goal, Rev), reverse(Rev, Path).

search([[Goal|T]|_], _, Goal, [Goal|T]) :- !.
search([[N|T]|Queue], Visited, Goal, Path) :-
    findall(M, (connected(N, M), \+ memberchk(M, Visited)), Found),
    sort(Found, Next),
    findall([M,N|T], member(M, Next), NewPaths),
    append(Queue, NewPaths, Queue2),
    append(Visited, Next, Visited2),
    search(Queue2, Visited2, Goal, Path).

main :-
    ( bfs(a, g, P) -> format('Shortest path: ~w~n', [P]) ; writeln('No path') ).

:- initialization(main).
