# Zadanie 1

# A

{"messages": ["hello", "world"]}
{"messages": ["hello", "world"], "model": "gpt"}
False
True
b jest płytką kopią a, więc messages są tym samym obiektem

# B

[[1, 2, 99], [3, 4]]
[[1, 2, 99], [100]]

# C

["Hello", "World"]
["Hello", "World"]
["Python"]
True

# Zadanie 2

# A

Złożoność O(n\*\*2), for sprawdza w liście, co ma złożoność O(n). Sprawdzenie czy element jest w liście ma taką samą złożoność

# B

O(n)

# C

O(n) bo w przeciwieństwie do A, tu sprawdzenie czy element jest w secie ma złożoność O(1)

# D

O(n)

# E

O(n)

# Zadanie 3

Tutaj lepsza byłaby różnica między setami - w ten sposób można sprawdzić zawieranie się jednego zbioru w drugim.

# Zadanie 4

Mamy pętlę for po rezultatach (userach) z wywołania group_messages_by_user(conversations). Trzeba najpierw wywołać to raz - czyli O(C + M). Potem dla każdego user_id, znów wowłujemy grupowanie, żeby wziąć wyniki wywołania dla tego usera. Czyli wowołujemy to tyle razy, ilu userów, złożoność grupowania O(C + M), dodatkowo dochodzi operacja policzenia wiadomości dla tego usera - O(N), gdzie N to tyle ile mamy wiadomości.
