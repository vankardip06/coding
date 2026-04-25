#include <stdio.h>
void main()
{
  int array[10], search, i, number;
  clrscr();
  printf("Enter the number of elements in array\n");
  scanf("%d", &number);
  printf("Enter %d numbers\n", number);
  for (i = 0; i < number; i++)
  {
    scanf("%d", &array[i]);
  }
  printf("Enter the number to search\n");
  scanf("%d", &search);
  for (i = 0; i < number; i++)
  {
    if (array[i] == search)  /* if required element found */
    {
      printf("%d is present at location %d\n", search, i + 1);
      break;
    }
  }
  if (i == number)
  {
    printf("%d is not present in array\n", search);
  }
  getch();
}