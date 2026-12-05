#include <iostream>
using namespace std;

struct Node
{
      int data;
      Node *l, *r;
};

Node *insert_bt()
{
      int x;
      cout << "Enter data (0 for no node): ";
      cin >> x;
      if (x == 0)
      {
            return nullptr;
      }

      Node *temp = new Node;
      temp->data = x;
      temp->l = temp->r = nullptr;

      cout << "Enter left child of this '" << x << "'\n";
      temp->l = insert_bt();
      cout << "Enter right child of this '" << x << "'\n";
      temp->r = insert_bt();

      return temp;
}

Node *insert_bst(Node *root, int x)
{
      if (root == nullptr)
      {
            Node *temp = new Node;
            temp->data = x;
            temp->l = temp->r = nullptr;
            return temp;
      }

      if (x < root->data)
      {
            root->l = insert_bst(root->l, x);
      }
      else if (x > root->data)
      {
            root->r = insert_bst(root->r, x);
      }
      return root;
}

void inorder(Node *root)
{
      if (root == nullptr)
      {
            return;
      }
      inorder(root->l);
      cout << root->data << " ";
      inorder(root->r);
}
void preorder(Node *root)
{
      if (root == nullptr)
      {
            return;
      }
      cout << root->data << " ";
      preorder(root->l);
      preorder(root->r);
}
void postorder(Node *root)
{
      if (root == nullptr)
      {
            return;
      }
      postorder(root->l);
      postorder(root->r);
      cout << root->data << " ";
}

void display_orders(Node *root)
{
      cout << "Pre-order: ";
      preorder(root);
      cout << endl;
      cout << "In-order: ";
      inorder(root);
      cout << endl;
      cout << "Post-order: ";
      postorder(root);
      cout << endl;
}

void do_bin_tree()
{
      Node *root = nullptr;
      root = insert_bt();
      display_orders(root);
}
void do_bin_search_tree()
{
      Node *root = nullptr;
      int n, x;
      cout << "Enter no. of elements: ";
      cin >> n;
      for (int i = 1; i <= n; i++)
      {
            cout << "Enter element: ";
            cin >> x;
            root = insert_bst(root, x);
      }
      display_orders(root);
}

int main()
{
      do_bin_tree();
      do_bin_search_tree();
      return 0;
}