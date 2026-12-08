/* ************************************************************************** */
/*                                                                            */
/*                                                        :::      ::::::::   */
/*   rev_print.c                                        :+:      :+:    :+:   */
/*                                                    +:+ +:+         +:+     */
/*   By: gproenca <gproenca@student.42.fr>          +#+  +:+       +#+        */
/*                                                +#+#+#+#+#+   +#+           */
/*   Created: 2026/10/30 15:51:49 by gproenca          #+#    #+#             */
/*   Updated: 2026/12/08 18:18:23 by gproenca         ###   ########.fr       */
/*                                                                            */
/* ************************************************************************** */

#include <unistd.h>

int	main(int argc, char **argv)
{
	int	i;

	i = 0;
	if (argc == 2)
	{
		while (argv[1][i]) // aqui andamos até a ultima casa.
			i++;
		i--; // voltamos 1 para sair do \0
		while (i >= 0) // verificamos que se nosso i for maior ou igual a 0
			write(1, &argv[1][i--], 1);
	} // ele escreve e volta uma casa.
	write(1, "\n", 1);
	return (0);
}
