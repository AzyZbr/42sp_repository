#include <unistd.h>

void	put_nbr(int n)
{
	char	c;

	if (n > 9) // se for maior q 9
		put_nbr(n / 10); // fazemos n divido por 10
	c = n % 10 + '0'; // pegamos o restante com %
	write(1, &c, 1); // e escrevemos
} //putnbr

int	main(void)
{
	int	i = 1;

	while (i <= 100) // se i for menor ou igual a 100
	{
		if (i % 15 == 0) // i % 15 == 0 escreve fizzbuzz
			write(1, "fizzbuzz", 8);
		else if (i % 3 == 0) // se for 3 == 0 fizz
			write(1, "fizz", 4);
		else if (i % 5 == 0) // se for 5 == 0 buzz
			write(1, "buzz", 4);
		else
			put_nbr(i); // se n for nenhum putnbr.
		write(1, "\n", 1); // \n dentro do while
		i++; // anda uma casa.
	}
	return (0);
}
