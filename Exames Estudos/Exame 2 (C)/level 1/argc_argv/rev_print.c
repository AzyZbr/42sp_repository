/* ************************************************************************** */
/*                                                                            */
/*                                                        :::      ::::::::   */
/*   rev_print.c                                        :+:      :+:    :+:   */
/*                                                    +:+ +:+         +:+     */
/*   By: gproenca <gproenca@student.42.fr>          +#+  +:+       +#+        */
/*                                                +#+#+#+#+#+   +#+           */
/*   Created: 2026/10/30 15:51:49 by gproenca          #+#    #+#             */
/*   Updated: 2026/12/01 18:10:29 by gproenca         ###   ########.fr       */
/*                                                                            */
/* ************************************************************************** */

#include <unistd.h>

int	main(int argc, char **argv)
{
	int	i;

	i = 0;
	if (argc == 2) //definimos que se tivermos 2 argumentos
	{
		while (argv[1][i] != '\0') //enquanto nosso argv for diferente do final
			i++; //ele anda uma casa
		while (argv[1][i] == '\0') //se for igual ao final;
		{ //ele escreve e volta uma casa com o i--;
			write(1, &argv[1][i], 1);
			i--;
		}
	}
	return (0); // e retornamos 0 novamente.
}

int	main(int argc, char **argv)
{
	int	i;

	i = 0;
	if (argc == 2)
	{
		while (argv[1][i] != '\0')
			i++;
		while (argv[1][i] == '\0')
		{
			write(1, &argv[1][i], 1);
			i--;
		}
	}
	return (0);
}
