unsigned char reverse_bits(unsigned char octet)
{
	int i; // i
	unsigned char result; //result

	i = 0;//valor de i
	result = 0;// valor de resultado
	while (i < 8)// se o i for menor que 8
	{
		result = (result << 1) | (octet & 1);//resultado igual mover o 1 para a esquerda
		octet = octet >> 1;//e o octet para a direita.
		i++;// anda uma casa
	}
	return (result);//retorna result
}
