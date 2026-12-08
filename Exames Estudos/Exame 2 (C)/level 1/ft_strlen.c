/* ************************************************************************** */
/*                                                                            */
/*                                                        :::      ::::::::   */
/*   ft_strlen.c                                        :+:      :+:    :+:   */
/*                                                    +:+ +:+         +:+     */
/*   By: gproenca <gproenca@student.42.fr>          +#+  +:+       +#+        */
/*                                                +#+#+#+#+#+   +#+           */
/*   Created: 2026/10/20 18:17:35 by gproenca          #+#    #+#             */
/*   Updated: 2026/11/27 13:30:09 by gproenca         ###   ########.fr       */
/*                                                                            */
/* ************************************************************************** */

int	ft_strlen(char *str)
{
	int	len; //contador
	int	i; //avançador

	i = 0;  //valores
	len = 0;
	while (str[i]) //verifica se o str é existente.
	{
		len++; //aumenta o valor de len e i ( ou seja aumenta o contador e avança uma casa.)
		i++;
	}
	return (len); // a gente retorna o contador.
}

int	ft_strlen(char *str)
{
	int	len;
	int	i;

	i = 0;
	len = 0;
	while (str[i])
	{
		len++;
		i++;
	}
	return (len);
}
