/* ************************************************************************** */
/*                                                                            */
/*                                                        :::      ::::::::   */
/*   rotone.c                                           :+:      :+:    :+:   */
/*                                                    +:+ +:+         +:+     */
/*   By: gproenca <gproenca@student.42.fr>          +#+  +:+       +#+        */
/*                                                +#+#+#+#+#+   +#+           */
/*   Created: 2026/11/27 13:44:47 by gproenca          #+#    #+#             */
/*   Updated: 2026/11/27 14:53:50 by gproenca         ###   ########.fr       */
/*                                                                            */
/* ************************************************************************** */

#include <unistd.h>

int	main(int argc, char **argv)
{
	int	i;

	i = 0;
	if (argc == 2)
	{
		while (argv[1][i]) //verifica se é true
		{
			if (argv[1][i] >= 'a' && argv[1][i] <= 'y')
				argv[1][i]++; // se for entre a a y, aumenta 1 com ++
			else if (argv[1][i] == 'z')
				argv[1][i] = 'a'; // se for z volta pra a
			else if (argv[1][i] >= 'A' && argv[1][i] <= 'Y')
				argv[1][i]++; // mesma coisa porem maiusculo
			else if (argv[1][i] == 'Z')
				argv[1][i] = 'A';
			write(1, &argv[1][i], 1);
			i++; //e no final dentro do while coloca o write e um i++;
		}
	}
	write(1, "\n", 1);
	return (0);
} //finaliza com write para o \n e o return 0.
