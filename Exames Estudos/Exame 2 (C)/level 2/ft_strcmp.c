int	ft_strcmp(char *s1, char *s2)
{
	int i; // defino o I

	i = 0; // dou um valor ao i
	while (s1[i] && s1[i] == s2[i]) // verifico se s1 e verdeiro e comparo s1 com s2
		i++; // anda uma casa
	return ((unsigned char)s1[i] - (unsigned char)s2[i]); // faco o return com s1 - s2
} // retorna com unsigned char em cada um.
