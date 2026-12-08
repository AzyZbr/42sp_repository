/* ************************************************************************** */
/*                                                                            */
/*                                                        :::      ::::::::   */
/*   ft_putstr.c                                        :+:      :+:    :+:   */
/*                                                    +:+ +:+         +:+     */
/*   By: gproenca <gproenca@student.42.fr>          +#+  +:+       +#+        */
/*                                                +#+#+#+#+#+   +#+           */
/*   Created: 2026/10/20 18:13:42 by gproenca          #+#    #+#             */
/*   Updated: 2026/12/01 18:16:29 by gproenca         ###   ########.fr       */
/*                                                                            */
/* ************************************************************************** */

#include <unistd.h>

void	ft_putstr(char *str)
{
	int	i; //declaramos um inteiro i, para identificar casas.

	i = 0; //damos um valor inicial
	while (str[i]) //enquanto nossa str for verdadeira.
	{
		write(1, &str[i], 1); // e aqui ele escreve oque existe dentro do STR
		i++; //e andamos uma casa.
	}
}

void	ft_pustr(char *str)
{
	int	i;

	i = 0;
	while (str[i])
	{
		write(1, &str[i], 1);
		i++;
	}
}

void	ft_putstr(char *str)
{
	int	i;

	i = 0;
	while (str[i])
	{
		write(1, &str[i], 1);
		i++;
	}
}
