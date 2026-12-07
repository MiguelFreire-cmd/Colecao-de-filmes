CREATE DATABASE if NOT exists colecao_filmes;
USE colecao_filmes;


CREATE TABLE IF NOT EXISTS tb_usuarios (
    id_login VARCHAR(50) NOT NULL,
    senha VARCHAR(255) NOT NULL,
    PRIMARY KEY (id_login)
);


CREATE TABLE IF NOT EXISTS tb_filmes (
    id_filme INT AUTO_INCREMENT NOT NULL,
    filme varchar(100) not null,
    genero VARCHAR(100) NOT NULL,
    realizador varchar(255) not null,
    streaming varchar(100) not null,
    data_de_lançamento date not null,
    id_login VARCHAR(50) NOT NULL,
    PRIMARY KEY (id_filme),
    FOREIGN KEY (id_login) REFERENCES tb_usuarios(id_login)
);