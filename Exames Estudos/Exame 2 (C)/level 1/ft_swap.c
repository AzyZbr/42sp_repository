/* ************************************************************************** */
/*                                                                            */
/*                                                        :::      ::::::::   */
/*   ft_swap.c                                          :+:      :+:    :+:   */
/*                                                    +:+ +:+         +:+     */
/*   By: gproenca <gproenca@student.42.fr>          +#+  +:+       +#+        */
/*                                                +#+#+#+#+#+   +#+           */
/*   Created: 2026/10/20 18:30:02 by gproenca          #+#    #+#             */
/*   Updated: 2026/11/27 13:34:44 by gproenca         ###   ########.fr       */
/*                                                                            */
/* ************************************************************************** */

#include <unistd.h>

void	ft_swap(int *a, int *b)
{
	int	temp; //definimos uma variavel temporaria.

	temp = *a; //nossa variavel temp, terá o valor de *a
	*a = *b; // o ponteiro *a tera o valor de *b
	*b = temp; // e o ponteiro *b terá o valor de temp, que é o valor antigo de *a.
}

void	ft_swap(int *a, int *b)
{
	int	temp;

	temp = *a;
	*a = *b;
	*b = temp;
}
