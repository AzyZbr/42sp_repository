#include <stddef.h>

size_t	ft_strcspn(const char *s, const char *reject)
{
	size_t	i; // i
	size_t	j; // j

	i = 0; // valor a i
	while (s[i])
	{
		j = 0; // valor a j
		while (reject[j]) // reject[j]
		{
			if (s[i] == reject[j]) // de o s[i] for == a reject[j] 
				return (i); // retorn i
			j++; // aumenta o j
		}
		i++; // aumenta o i
	}
	return (i); // retorna o i novamente.
}
