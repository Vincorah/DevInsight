from django.shortcuts import render, get_object_or_404, redirect
from django.core.paginator import Paginator
from django.db.models import Q
from django.contrib import messages
from django.http import JsonResponse
from .models import Post, Category, Tag, Comment, NewsletterSubscriber


def home(request):
    """Homepage with hero, featured post, categories, and latest posts."""
    featured_post = Post.objects.filter(status='published', is_featured=True).first()
    latest_posts = Post.objects.filter(status='published').order_by('-created_at')[:6]
    categories = Category.objects.all()
    total_posts = Post.objects.filter(status='published').count()

    context = {
        'featured_post': featured_post,
        'latest_posts': latest_posts,
        'categories': categories,
        'total_posts': total_posts,
    }
    return render(request, 'blog/index.html', context)


def post_list(request):
    """All published posts, paginated, optionally filtered by category."""
    posts = Post.objects.filter(status='published')
    categories = Category.objects.all()
    tags = Tag.objects.all()

    # Category filter via query param
    category_slug = request.GET.get('category')
    active_category = None
    if category_slug:
        active_category = get_object_or_404(Category, slug=category_slug)
        posts = posts.filter(category=active_category)

    # Tag filter via query param
    tag_slug = request.GET.get('tag')
    active_tag = None
    if tag_slug:
        active_tag = get_object_or_404(Tag, slug=tag_slug)
        posts = posts.filter(tags=active_tag)

    # Popular posts for sidebar
    popular_posts = Post.objects.filter(status='published').order_by('-views_count')[:5]

    paginator = Paginator(posts, 9)
    page_number = request.GET.get('page')
    page_obj = paginator.get_page(page_number)

    context = {
        'page_obj': page_obj,
        'categories': categories,
        'tags': tags,
        'active_category': active_category,
        'active_tag': active_tag,
        'popular_posts': popular_posts,
    }
    return render(request, 'blog/post_list.html', context)


def post_detail(request, slug):
    """Single post detail with comments and related posts."""
    post = get_object_or_404(Post, slug=slug, status='published')

    # Increment view count
    post.views_count += 1
    post.save(update_fields=['views_count'])

    # Approved comments
    comments = post.approved_comments()

    # Related posts (same category, excluding current)
    related_posts = Post.objects.filter(
        status='published',
        category=post.category
    ).exclude(id=post.id).order_by('-created_at')[:3]

    # Handle comment submission
    new_comment = None
    if request.method == 'POST':
        name = request.POST.get('name', '').strip()
        email = request.POST.get('email', '').strip()
        body = request.POST.get('body', '').strip()

        if name and email and body:
            new_comment = Comment.objects.create(
                post=post,
                name=name,
                email=email,
                body=body,
            )
            messages.success(request, 'Your comment has been submitted and is awaiting approval.')
            return redirect('post_detail', slug=slug)
        else:
            messages.error(request, 'Please fill in all fields.')

    context = {
        'post': post,
        'comments': comments,
        'related_posts': related_posts,
        'new_comment': new_comment,
    }
    return render(request, 'blog/post_detail.html', context)


def category_posts(request, slug):
    """Posts filtered by category."""
    category = get_object_or_404(Category, slug=slug)
    posts = Post.objects.filter(status='published', category=category)

    paginator = Paginator(posts, 9)
    page_number = request.GET.get('page')
    page_obj = paginator.get_page(page_number)

    context = {
        'category': category,
        'page_obj': page_obj,
    }
    return render(request, 'blog/category_posts.html', context)


def search_posts(request):
    """Search posts by title and content."""
    query = request.GET.get('q', '').strip()
    results = Post.objects.none()

    if query:
        results = Post.objects.filter(
            Q(title__icontains=query) | Q(content__icontains=query) | Q(excerpt__icontains=query),
            status='published'
        ).distinct()

    paginator = Paginator(results, 9)
    page_number = request.GET.get('page')
    page_obj = paginator.get_page(page_number)

    context = {
        'query': query,
        'page_obj': page_obj,
    }
    return render(request, 'blog/search_results.html', context)


def about(request):
    """About page."""
    categories = Category.objects.all()
    total_posts = Post.objects.filter(status='published').count()
    context = {
        'categories': categories,
        'total_posts': total_posts,
    }
    return render(request, 'blog/about.html', context)


def subscribe(request):
    """Handle newsletter subscription."""
    if request.method == 'POST':
        email = request.POST.get('email', '').strip()

        if not email:
            if request.headers.get('X-Requested-With') == 'XMLHttpRequest':
                return JsonResponse({'success': False, 'message': 'Please enter a valid email.'})
            messages.error(request, 'Please enter a valid email.')
            return redirect(request.META.get('HTTP_REFERER', '/'))

        subscriber, created = NewsletterSubscriber.objects.get_or_create(
            email=email,
            defaults={'is_active': True}
        )

        if created:
            msg = 'Thank you for subscribing! 🎉'
        elif not subscriber.is_active:
            subscriber.is_active = True
            subscriber.save()
            msg = 'Welcome back! Your subscription has been reactivated.'
        else:
            msg = 'You are already subscribed!'

        if request.headers.get('X-Requested-With') == 'XMLHttpRequest':
            return JsonResponse({'success': True, 'message': msg})

        messages.success(request, msg)
        return redirect(request.META.get('HTTP_REFERER', '/'))

    return redirect('home')
