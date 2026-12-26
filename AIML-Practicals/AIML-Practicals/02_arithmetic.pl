% Practical 2: Arithmetic, factorial and Fibonacci series using recursion

arithmetic(A, B) :-
    Sum is A + B, Diff is A - B, Prod is A * B,
    format('Sum=~w Difference=~w Product=~w~n', [Sum, Diff, Prod]),
    (   B =\= 0
    ->  Q is A / B, R is A mod B, format('Quotient=~w Remainder=~w~n', [Q, R])
    ;   writeln('Division by zero is not allowed')
    ).

factorial(0, 1).
factorial(N, F) :-
    N > 0, M is N - 1, factorial(M, F1), F is N * F1.

fib(0, 0).
fib(1, 1).
fib(N, F) :-
    N > 1, A is N - 1, B is N - 2,
    fib(A, FA), fib(B, FB), F is FA + FB.

fib_series(N, Series) :-
    Last is N - 1,
    findall(F, (between(0, Last, I), once(fib(I, F))), Series).

main :-
    arithmetic(17, 5),
    once(factorial(5, F)), format('Factorial of 5 = ~w~n', [F]),
    fib_series(10, S), format('Fibonacci series: ~w~n', [S]).

:- initialization(main).
