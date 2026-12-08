#include <stdlib.h>
#include <stdio.h>
#include <unistd.h>

int	main(int argc, char **argv)
{
	int	a; // a
	int	b; // b

	if (argc == 4) // se receber 4 arg
	{
		a = atoi(argv[1]); // o primeiro fica com atoi
		b = atoi(argv[3]); // o terceiro fica com atoi
		if (argv[2][0] == '+') // se for o segundo
			printf("%d", a + b); // printf com %d a+b
		else if (argv[2][0] == '-') // se for igual a menos
			printf("%d", a - b); // printf %d com a-b
		else if (argv[2][0] == '*') // se for igual a *
			printf("%d", a * b); // printf %d com a*b
		else if (argv[2][0] == '/') // se for igual divisão
			printf("%d", a / b); // printf %d com a/b
		else if (argv[2][0] == '%') // se for porcentagem
			printf("%d", a % b); // printf %d com a%b
	}
	printf("\n");
	return (0);
}
