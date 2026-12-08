#include <unistd.h>

int main(int argc, char **argv)
{
	int i;
	char c;

	if (argc == 2)
	{
		i = 0;
		while (argv[1][i])
		{
			c = argv[1][i]; // recebe arg
			if (c >= 'A' && c <= 'Z') // se for de A a Z
			{
				write(1, "_", 1); //escreve _
				c += 32; // e aumenta + 32
			}
			write(1, &c, 1);
			i++;
		}
	}
	write(1, "\n", 1);
	return (0);
}