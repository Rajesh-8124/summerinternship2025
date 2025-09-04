#include <stdio.h>

int main() {
    int arr[100], n, pos, value, choice;

    printf("Enter number of elements in array: ");
    scanf("%d", &n);

    printf("Enter %d Elements:\n", n);
    for (int i = 0; i < n; i++) {
        scanf("%d", &arr[i]);
    }

    printf("\nChoose Operation:\n");
    printf("1. Insert an element \n");
    printf("2. Replace an element \n");
    printf("3. Delete an element \n");
    printf("Enter your choice: ");
    scanf("%d", &choice);

    switch (choice) {
        case 1: 
            printf("Enter position (0 to %d): ", n);
            scanf("%d", &pos);
            printf("Enter value to insert: ");
            scanf("%d", &value);

            if (pos < 0 || pos > n) {
                printf("Invalid position!\n");
            } else {
                for (int i = n; i > pos; i--) {
                    arr[i] = arr[i - 1];
                }
                arr[pos] = value;
                n++; 
                printf("\nArray after Insertion:\n");
                for (int i = 0; i < n; i++) {
                    printf("%d ", arr[i]);
                }
            }
            break;

        case 2:
            printf("Enter position (0 to %d): ", n - 1);
            scanf("%d", &pos);
            printf("Enter new value: ");
            scanf("%d", &value);

            if (pos < 0 || pos >= n) {
                printf("Invalid position!\n");
            } else {
                arr[pos] = value;
                printf("\nArray after Replacement:\n");
                for (int i = 0; i < n; i++) {
                    printf("%d ", arr[i]);
                }
            }
            break;

        case 3: 
            printf("Enter position (0 to %d): ", n - 1);
            scanf("%d", &pos);

            if (pos < 0 || pos >= n) {
                printf("Invalid position!\n");
            } else {
                for (int i = pos; i < n - 1; i++) {
                    arr[i] = arr[i + 1];
                }
                n--; 
                printf("\nArray after Deletion:\n");
                for (int i = 0; i < n; i++) {
                    printf("%d ", arr[i]);
                }
            }
            break;

    return 0;
}
}