CREATE TABLE Livros (
    id int primary key,
    titulo varchar(100) NOT NULL,
    autor varchar(100),
    ano int,
    genero varchar(100),
    disponivel boolean DEFAULT FALSE
);

INSERT INTO Livros (id, titulo, autor, ano, genero, disponivel) 
VALUES (1, 'Dom Casmurro', 'Machado de Assis', 1899, 'Romance', TRUE);

INSERT INTO Livros (id, titulo, autor, ano, genero, disponivel) 
VALUES (2, '1984', 'George Orwell', 1949, 'Ficção Científica', TRUE);

INSERT INTO Livros (id, titulo, autor, ano, genero, disponivel) 
VALUES (3, 'O Pequeno Príncipe', 'Antoine de Saint-Exupéry', 1943, 'Fábula', TRUE);

INSERT INTO Livros (id, titulo, autor, ano, genero, disponivel) 
VALUES (4, 'Clean Code', 'Robert C. Martin', 2008, 'Tecnologia', TRUE);

INSERT INTO Livros (id, titulo, autor, ano, genero, disponivel) 
VALUES (5, 'A Hora da Estrela', 'Clarice Lispector', 1977, 'Ficção', TRUE);

SELECT * FROM Livros WHERE disponivel = TRUE;

UPDATE Livros SET disponivel = FALSE WHERE titulo = '1984';

SELECT * FROM Livros ORDER BY ano DESC;

DELETE FROM Livros WHERE ano < 1940;

DROP TABLE Livros;

CREATE TABLE Livros (
    id int primary key,
    titulo varchar(100) NOT NULL,
    autor varchar(100),
    ano int,
    genero varchar(100),
    disponivel boolean DEFAULT FALSE
);