# Semana-3---Trilha-de-Python
Desafio e readme da Semana 3

O programa recebe as listas de dados contendo o nome dos reagentes, os lotes e a pureza de cada um, podendo ter reagentes repetidos ou não. Então será utilizada a função set para remover os dados de reagentes repetidos juntamente da variável quantidade_reagentes que irá conter o comprimento/número de reagentes e exibirá ao usuário em seguida.
Após isso, o zip é utilizado para juntar as informações ordenadamente e então transformada em lista para exibição ao usuário como lista de tuplas de cada reagente. Seguidamente, é criado um loop utilizando for para cada valor dentro da lista_geral de forma a realizar unpacking dos valores e exibir separadamente cada informação por reagente ao usuário. Por fim utilizando list comprehension na lista_geral ocorre o seguinte: Cada valor de pureza passará por um teste de verificação no qual serão captados aqueles que forem maior que 98% e assim a lista_final atribuirá desses valores o fator de índice[1] referente ao código do lote, então exibindo apenas esses códigos considerados aprovados para uso ao usuário e então encerra-se o programa.

Respostas às perguntas
1 - Pois o dicionário retém apenas duas informações por índice, não conseguiria captar as três informações necessárias para uso no programa, sendo incorreto.
2 - O zip armazena na memória tuplas ordenadas contendo na sequência o reagente, seu código e sua pureza para poder ser iterado depois.
3 - Ele deixa o processo mais organizado, com menos linhas de código e facilita a leitura em python já que o programa compila linha por linha, então uma linha só que conjectura tudo agiliza bem o processo.