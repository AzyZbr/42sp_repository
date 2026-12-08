int	max(int *tab, unsigned int len)
{
	unsigned int	i; // unsigned int i
	int				maior; // maior

	if (len == 0) // se nosso len for igual a 0
		return (0); // retorna 0
	i = 1; // valor a i
	maior = tab[0]; // passamos o valor de tab ao maior
	while (i < len) // enquanto i for menor que len
	{
		if (tab[i] > maior) // se tab for maior que maior
			maior = tab[i]; // maior igual tab
		i++; // aumenta uma casa
	}
	return (maior); // retorna o maior.
}
