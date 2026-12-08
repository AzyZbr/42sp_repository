char	*ft_strrev(char *str)
{
	int	i; // i
	int	j; // j
	char	temp; // swap

	i = 0; // valor a i
	while (str[i]) // se for real anda ao final
		i++; 
	i--; // volta uma
	j = 0; // valor a j
	while (j < i) // se j for menor que i
	{
		temp = str[j]; // swap com [i] [j]
		str[j] = str[i];
		str[i] = temp;
		j++; // aumenta j
		i--; // diminui i
	}
	return (str); // retorna apenas str.
}
