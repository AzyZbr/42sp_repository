#include <stdlib.h>

char	*ft_strdup(char *src)
{
	int		i; // int i
	char	*copy; // ponteiro de copy

	i = 0; // valor a i
	while (src[i]) // se for true
		i++; // aumenta 
	copy = malloc(sizeof(char) * (i + 1)); // malloc no copy
	if (!copy) // se for diferente de copy
		return (NULL); // retorna nada.
	i = 0; // valor de i
	while (src[i]) // se for true novamente
	{
		copy[i] = src[i]; // copy == src
		i++; // aumenta uma casa em ambos.
	}
	copy[i] = '\0'; // se for igual ao final
	return (copy); // retorna copy
}
