% Practical 1: Student-Course knowledge base (facts, predicates, clauses, goals)
% Run: swipl 01_knowledge_base.pl

student(rahul).
student(priya).
student(aman).

course(ai).
course(dbms).
course(python).

enrolled(rahul, ai).
enrolled(rahul, dbms).
enrolled(priya, ai).
enrolled(priya, python).
enrolled(aman, dbms).

likes(rahul, ai).
likes(priya, python).

% Rules
classmates(X, Y, C) :- enrolled(X, C), enrolled(Y, C), X @< Y.
enjoys_course(S, C) :- enrolled(S, C), likes(S, C).

main :-
    writeln('Students enrolled in AI:'),
    forall(enrolled(S, ai), writeln(S)),
    writeln('Classmates:'),
    forall(classmates(X, Y, C), format('~w and ~w in ~w~n', [X, Y, C])),
    writeln('Enrolled and likes the course:'),
    forall(enjoys_course(S, C), format('~w -> ~w~n', [S, C])).

:- initialization(main).
