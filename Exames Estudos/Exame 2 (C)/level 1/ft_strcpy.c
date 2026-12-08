/* ************************************************************************** */
/*                                                                            */
/*                                                        :::      ::::::::   */
/*   ft_strcpy.c                                        :+:      :+:    :+:   */
/*                                                    +:+ +:+         +:+     */
/*   By: gproenca <gproenca@student.42.fr>          +#+  +:+       +#+        */
/*                                                +#+#+#+#+#+   +#+           */
/*   Created: 2026/10/20 18:23:05 by gproenca          #+#    #+#             */
/*   Updated: 2026/11/27 13:31:21 by gproenca         ###   ########.fr       */
/*                                                                            */
/* ************************************************************************** */

#include <unistd.h>

char	*ft_strcpy(char *s1, char *s2)
{
	char	*res; // declara um variavel resultado

	res = s1; // o valor de s1 sera o valor de res.
	while (*s2)
	{
		*s1 = *s2; // aqui copiamos o s2 para o s1
		s1++; //e aqui avançamos uma casa em cada um.
		s2++;
	}
	*s1 = '\0'; // aqui falamos que se o nosso s1 for igual ao final, termina.
	return (res); // retornamos o valor de s1.
}

char	*ft_strcpy(char *s1, char *s2)
{
	char	*res;

	res = s1;
	while (*s2)
	{
		*s1 = *s2;
		s1++;
		s2++;
	}
	*s1 = '\0';
	return (res);
}
