unsigned char	swap_bits(unsigned char octet)
{
	return ((octet >> 4) | (octet << 4));//retorna o octet 4 para a direita e 4 para esquerda.
}
// funciona como um swap de bits literalmente.