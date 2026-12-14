#include <iostream>
#include <queue>
#include <vector>
#include <string>
using namespace std;
struct Node {
    char ch;
    int freq;
    Node *left, *right;
    Node(char c, int f, Node* l = nullptr, Node* r = nullptr)
        : ch(c), freq(f), left(l), right(r) {}
};
struct Compare {
    bool operator()(Node* a, Node* b) const {
        return a->freq > b->freq;
    }
};
void printCodes(Node* root, string& code) {
    if (!root->left && !root->right) {
        cout << root->ch << ": " << (code.empty() ? "0" : code) << endl;
        return;
    }
    code.push_back('0');
    printCodes(root->left, code);
    code.back() = '1';
    printCodes(root->right, code);
    code.pop_back();
}
void cleanup(Node* root) {
    if (!root) return;
    cleanup(root->left);
    cleanup(root->right);
    delete root;
}
int main() {
    char chars[] = {'A','B','C','D','E','F'};
    int freq[] = {5,9,12,13,16,45};
    priority_queue<Node*, vector<Node*>, Compare> pq;
    for (int i = 0; i < 6; i++) pq.push(new Node(chars[i], freq[i]));
    while (pq.size() > 1) {
        Node* left = pq.top(); pq.pop();
        Node* right = pq.top(); pq.pop();
        pq.push(new Node('$', left->freq + right->freq, left, right));
    }
    string code;
    printCodes(pq.top(), code);
    cleanup(pq.top());
}
// Tree construction O(n log n) time, O(n) space; printing adds code lengths.
