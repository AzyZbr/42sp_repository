int	max(int *tab, unsigned int len)
{
	unsigned int	i;
	int				maior;

	if (len == 0)
		return (0);
	i = 1;
	maior = tab[0];
	while (i < len)
	{
		if (tab[i] > maior)
			maior = tab[i];
		i++;
	}
	return (maior);
}