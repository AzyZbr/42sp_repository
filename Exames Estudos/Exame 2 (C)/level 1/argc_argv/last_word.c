#include <unistd.h>

int main(int argc, char **argv)
{
	int i; //declara o i
	int start; //declara uma inteiro start

	if (argc == 2) // se receber 2 argumentos
	{
		i = 0;
		while (argv[1][i]) // se ainda for existente anda uma casa
			i++;
		while (i > 0 && (argv[1][i - 1] == ' '
				|| argv[1][i - 1] == '\t'))
			i--; //se o i for menor que 0 e na casa antes do final for igual a espaço e \t
		start = i; // define start como i ou seja ele começa do final.
		while (i > 0 && argv[1][i - 1] != ' '
				&& argv[1][i - 1] != '\t')
			i--; // novamente um while com verificação, porem o i vai diminuindo.
		write(1, &argv[1][i], start - i);
	} // no primeiro write escrevemos e colocamos o start - i.
	write(1, "\n", 1);
	return (0);
}
