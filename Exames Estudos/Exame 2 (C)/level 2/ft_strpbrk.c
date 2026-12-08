#include <stddef.h>

char	*ft_strpbrk(const char *s1, const char *s2)
{
	int	i; // i
	int	j; // j

	i = 0; // valor a i
	while (s1[i]) // s1 true
	{
		j = 0; // valor a j
		while (s2[j]) // s2 true
		{
			if (s1[i] == s2[j]) // se for igual 
				return ((char *)&s1[i]); // retorna ((char *)&s1[i]
			j++;
		} // aumenta ambos.
		i++;
	}
	return (NULL); // retorna Nada.
}
