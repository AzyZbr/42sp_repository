/* ************************************************************************** */
/*                                                                            */
/*                                                        :::      ::::::::   */
/*   first_word.c                                       :+:      :+:    :+:   */
/*                                                    +:+ +:+         +:+     */
/*   By: gproenca <gproenca@student.42.fr>          +#+  +:+       +#+        */
/*                                                +#+#+#+#+#+   +#+           */
/*   Created: 2026/10/30 15:37:37 by gproenca          #+#    #+#             */
/*   Updated: 2026/12/08 18:09:55 by gproenca         ###   ########.fr       */
/*                                                                            */
/* ************************************************************************** */

#include <unistd.h>

int	main(int argc, char **argv)
{
	int	i; // definimos uma inteiro I

	i = 0; // demos valor
	if (argc == 2) // se recebermos 2 argumentos
	{
		while (argv[1][i] == ' ' || argv[1][i] == '\t')
			i++;
		while (argv[1][i] && argv[1][i] != ' ' && argv[1][i] != '\t')
		{ // um validador e um verificador para ver se ainda é verdadeiro o argv 
			write(1, &argv[1][i], 1); // escreve
			i++; // anda uma casa.
		}
	}
	write(1, "\n", 1); //coloca um quebra de linha.
	return (0); // e retornamos 0.
}
