int	is_power_of_2(unsigned int n)
{
	if (n == 0) // se n for igual a 0
		return (0); // retorna 0
	while (n % 2 == 0) // se n porcetagem de 2 for 0 (se for par)
		n = n / 2; // n = n divido por 2
	return (n == 1); // retorna n == 1
}
