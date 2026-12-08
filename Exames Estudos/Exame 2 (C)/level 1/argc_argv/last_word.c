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
			i--; //se o i for meno que 0 ou na casa antes do final for igual a espaço e \t
		start = i; // ele volta uma casa
		while (i > 0 && argv[1][i - 1] != ' '
				&& argv[1][i - 1] != '\t')
			i--; // 
		write(1, &argv[1][i], start - i);
	}
	write(1, "\n", 1);
	return (0);
}
